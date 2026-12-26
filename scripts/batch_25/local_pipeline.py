"""The deterministic half of the batch, run on every core. No model tokens.

Stages
  prefetch   OmniPath, SIGNOR, Open Targets, ClinicalTrials.gov, Europe PMC per
             programme, and the compact digest a worker reads first
  discover   run the standardised open citation-graph discovery provider
             (OpenAlex CC0 + Europe PMC + 1-hop citation snowballing) to write
             discovery_dois.txt + discovery_manifest.json uniformly across all
             selected programmes (drop-in replacement for Undermind)
  index      download open-access full text for every candidate paper and build
             the local sentence index a worker searches (passages.py)
  verify     assemble each programme whose four Phase A/B files exist and run the
             deterministic verifier and adjudicator against the one shared
             online-FDR ledger, in programme order, so the ledger is reproducible
  dashboard  rewrite pipeline_live_status.html from whatever is on disk
  all        prefetch, discover, index, verify, dashboard
  fresh      start a run from scratch: move the previous outputs to _archive/<label>,
             seal new specifications, redo prefetch, discovery, and index under
             one uniform discovery provider, and write the scripted registry claims

Programmes are independent for prefetch and index, so those stages fan out over
a process pool sized to the machine (os.process_cpu_count()), with threads
inside each process for the network waits. The verifier is sequential on
purpose: the online-FDR test order is part of the result.

  uv run python scripts/batch_25/local_pipeline.py all
  uv run python scripts/batch_25/local_pipeline.py prefetch --only 06,07 --jobs 2
  uv run python scripts/batch_25/local_pipeline.py verify --only 06
  uv run python scripts/batch_25/local_pipeline.py fresh --label trial_2026-12-22
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

BATCH = ROOT / "output" / "batch_25"
DATA = ROOT / "data" / "batch_25"
OMNIPATH = ROOT / "data" / "gp_source" / "omnipath_interactions.tsv"
LEDGER = BATCH / "online_fdr_ledger.json"
STATUS = BATCH / "local_status.json"
PHASE_FILES = ["phase_a_literature.json", "phase_a_causal.json",
               "phase_a_orthogonal.json", "phase_b_adversarial.json"]


def cores() -> int:
    return getattr(os, "process_cpu_count", os.cpu_count)() or 1


def programme_ids(only: str | None) -> list[str]:
    ids = sorted(p.stem for p in DATA.glob("*.json"))
    if not only:
        return ids
    wanted = {w.strip().zfill(2) for w in only.split(",") if w.strip()}
    return [i for i in ids if i.split("_")[0] in wanted]


# --------------------------------------------------------------------------- status file
def record(stage: str, done: int, total: int, note: str = "") -> None:
    """Write progress where the dashboard can read it."""
    status = json.loads(STATUS.read_text(encoding="utf-8")) if STATUS.exists() else {"stages": {}}
    status["stages"][stage] = {
        "done": done, "total": total, "note": note,
        "updated": datetime.now(UTC).strftime("%H:%M:%SZ"),
    }
    STATUS.write_text(json.dumps(status, indent=1), encoding="utf-8")


# --------------------------------------------------------------------------- jobs (run in workers)
def job_prefetch(pid: str) -> dict:
    from prefetch import run_prefetch
    return run_prefetch(DATA / f"{pid}.json", BATCH / pid, OMNIPATH)


def job_discover(pid: str) -> dict:
    from open_discovery import run_open_discovery
    return run_open_discovery(DATA / f"{pid}.json", BATCH / pid)


def _index_with_provider(pid: str, provider: str, rebuild: bool = False) -> dict:
    from passages import add, build
    started = time.time()
    counts = build(BATCH / pid, maximum=80, threads=8, rebuild=rebuild)
    extra_papers = 0
    if provider == "open_citation_graph":
        dois_file = BATCH / pid / "discovery_dois.txt"
    elif provider == "undermind":
        dois_file = BATCH / pid / "undermind_dois.txt"
    else:
        dois_file = None
    if dois_file is not None and dois_file.exists():
        dois = [d.strip() for d in dois_file.read_text(encoding="utf-8").split() if d.strip()]
        if dois:
            extra_papers = len(add(BATCH / pid, dois, threads=8))
    return {"programme": pid, "provider": provider, "seconds": round(time.time() - started, 1),
            "discovery_papers": extra_papers, **counts}


def job_index_open(pid: str) -> dict:
    return _index_with_provider(pid, "open_citation_graph", rebuild=False)


def job_index_open_rebuild(pid: str) -> dict:
    return _index_with_provider(pid, "open_citation_graph", rebuild=True)


def job_index_undermind(pid: str) -> dict:
    return _index_with_provider(pid, "undermind", rebuild=False)


def job_index_undermind_rebuild(pid: str) -> dict:
    return _index_with_provider(pid, "undermind", rebuild=True)


def job_index_prefetch_only(pid: str) -> dict:
    return _index_with_provider(pid, "prefetch_only", rebuild=False)


def job_index_prefetch_only_rebuild(pid: str) -> dict:
    return _index_with_provider(pid, "prefetch_only", rebuild=True)


def assert_uniform_discovery_provider(ids: list[str], provider: str) -> None:
    """Refuse mixed-provider batches so retrieval recall stays uniform across cohorts."""
    if provider == "undermind":
        missing = [i for i in ids if not (BATCH / i / "undermind_dois.txt").exists()]
        if missing:
            raise SystemExit(
                f"Uniformity guard blocked mixed-provider batch: --discovery-provider=undermind "
                f"requires undermind_dois.txt for all {len(ids)} programmes, but {len(missing)} "
                f"are missing (e.g. {', '.join(missing[:5])}). Supply the missing Undermind DOI "
                f"files or rerun uniformly with --discovery-provider open_citation_graph."
            )
    elif provider == "open_citation_graph":
        missing = [i for i in ids if not (BATCH / i / "discovery_dois.txt").exists()]
        if missing:
            raise SystemExit(
                f"Uniformity guard blocked batch: --discovery-provider=open_citation_graph "
                f"requires discovery_dois.txt for all {len(ids)} programmes, but {len(missing)} "
                f"are missing. Run the 'discover' stage first."
            )


def _select_index_job(provider: str, rebuild: bool):
    table = {
        ("open_citation_graph", False): job_index_open,
        ("open_citation_graph", True): job_index_open_rebuild,
        ("undermind", False): job_index_undermind,
        ("undermind", True): job_index_undermind_rebuild,
        ("prefetch_only", False): job_index_prefetch_only,
        ("prefetch_only", True): job_index_prefetch_only_rebuild,
    }
    return table[(provider, rebuild)]


def job_seal(pid: str) -> dict:
    subprocess.run([sys.executable, str(HERE / "seal_spec.py"), str(DATA / f"{pid}.json"), str(BATCH / pid)],
                   check=True, capture_output=True, text=True)
    return {"programme": pid}


def job_registry(pid: str) -> dict:
    from registry_claims import build_registry_claims
    claims = build_registry_claims(BATCH / pid)
    (BATCH / pid / "registry_claims.json").write_text(
        json.dumps({"causal_claims": claims}, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"programme": pid, "registry_claims": len(claims)}


# Inputs that survive a fresh start: the Undermind papers and the local index (which
# is rebuilt, but only after the move). Everything a previous run produced is archived.
KEEP_ON_FRESH = ("undermind.json", "undermind_dois.txt", "fulltext.sqlite")


def stage_archive(ids: list[str], label: str) -> int:
    """Move a previous run's outputs to _archive/<label> so the next run starts clean."""
    root = BATCH / "_archive" / label
    moved = 0
    for pid in ids:
        source = BATCH / pid
        if not source.exists():
            continue
        for item in sorted(source.iterdir()):
            if item.name.startswith(KEEP_ON_FRESH):
                continue
            destination = root / pid
            destination.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), destination / item.name)
            moved += 1
    for name in sorted(p.name for p in BATCH.glob("online_fdr_ledger*.json")) + [
            "local_status.json", "pipeline_live_status.html"]:
        if (BATCH / name).exists():
            root.mkdir(parents=True, exist_ok=True)
            shutil.move(str(BATCH / name), root / name)
            moved += 1
    print(f"[fresh] moved {moved} items to {root.relative_to(ROOT)}", flush=True)
    return moved


def fan_out(stage: str, job, ids: list[str], jobs: int, ready=lambda pid: True) -> list[dict]:
    todo = [i for i in ids if ready(i)]
    skipped = len(ids) - len(todo)
    done, results = 0, []
    record(stage, 0, len(todo), f"{jobs} processes" + (f", {skipped} already done" if skipped else ""))
    if not todo:
        return results
    started = time.time()
    with ProcessPoolExecutor(max_workers=min(jobs, len(todo))) as pool:
        futures = {pool.submit(job, pid): pid for pid in todo}
        for future in as_completed(futures):
            pid = futures[future]
            try:
                results.append(future.result())
                done += 1
                print(f"[{stage}] {pid} done ({done}/{len(todo)})", flush=True)
            except Exception as error:  # report, keep the others going
                print(f"[{stage}] {pid} FAILED: {error!r}", flush=True)
                results.append({"programme": pid, "error": repr(error)})
            record(stage, done, len(todo), f"{round(time.time() - started)} s elapsed")
    return results


# --------------------------------------------------------------------------- verify
def phase_files_complete(pid: str) -> bool:
    """All four Phase files exist and none is marked as a partial write.

    Workers write early and mark that file "status": "partial", then rewrite it
    as "complete", so a usage-limit cut-off keeps what they had. A partial file
    is never adjudicated.
    """
    for name in PHASE_FILES:
        path = BATCH / pid / name
        if not path.exists():
            return False
        try:
            if json.loads(path.read_text(encoding="utf-8")).get("status") == "partial":
                print(f"[verify] {pid}: {name} is still partial, skipped", flush=True)
                return False
        except json.JSONDecodeError:
            return False
    return True


def stage_verify(ids: list[str], reverify: bool, fresh_ledger: bool) -> list[dict]:
    """Adjudicate programmes whose four Phase files exist, in order, into one shared ledger.

    A programme that already has a run_summary.json is left alone: adjudicating
    it again would append a second test to the cumulative online-FDR ledger.
    Re-verifying everything is allowed only together with --fresh-ledger, which
    keeps the old ledger as a dated backup and rebuilds the ledger from scratch
    in programme order.
    """
    from assemble_and_run import run_programme
    if reverify:
        if not fresh_ledger:
            raise SystemExit("--reverify would append duplicate tests to the shared online-FDR ledger. "
                             "Add --fresh-ledger to back it up and rebuild it in programme order.")
        if LEDGER.exists():
            backup = LEDGER.with_name(f"online_fdr_ledger.{datetime.now(UTC):%Y%m%dT%H%M%SZ}.bak.json")
            LEDGER.rename(backup)
            print(f"[verify] previous ledger kept as {backup.name}", flush=True)
        ids = programme_ids(None)
    todo = [i for i in ids
            if phase_files_complete(i)
            and (reverify or not (BATCH / i / "run_summary.json").exists())]
    record("verify", 0, len(todo), "sequential: the FDR order is part of the result")
    out = []
    for n, pid in enumerate(todo, start=1):
        started = time.time()
        summary = run_programme(DATA / f"{pid}.json", BATCH / pid, LEDGER)
        print(f"[verify] {pid} {summary['verdict']} in {time.time() - started:.1f} s ({n}/{len(todo)})", flush=True)
        out.append({"programme": pid, "verdict": summary["verdict"]})
        record("verify", n, len(todo))
    return out


def stage_dashboard() -> None:
    from render_dashboard import main as render
    sys.argv = ["render_dashboard", str(BATCH), str(BATCH / "pipeline_live_status.html")]
    render()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("stage", choices=["prefetch", "discover", "index", "verify", "dashboard", "all", "fresh", "status"])
    parser.add_argument("--label", help="archive name for the fresh stage, for example trial_2026-12-22")
    parser.add_argument("--only", help="comma-separated programme numbers, for example 06,07")
    parser.add_argument("--jobs", type=int, default=cores(), help=f"processes (default: all {cores()} cores)")
    parser.add_argument("--force", action="store_true", help="redo prefetch, discover, and index even if their output exists")
    parser.add_argument("--reverify", action="store_true", help="adjudicate again (needs --fresh-ledger)")
    parser.add_argument("--fresh-ledger", action="store_true", help="back up and rebuild the online-FDR ledger")
    parser.add_argument(
        "--discovery-provider",
        choices=["open_citation_graph", "undermind", "prefetch_only"],
        default="open_citation_graph",
        help="uniform deep-discovery provider enforced across all selected programmes (default: open_citation_graph)",
    )
    args = parser.parse_args()
    ids = programme_ids(args.only)
    provider = args.discovery_provider

    if args.stage == "status":
        print(json.dumps(json.loads(STATUS.read_text()) if STATUS.exists() else {}, indent=1))
        return
    started = time.time()
    if args.stage == "fresh":
        if not args.label:
            raise SystemExit("fresh needs --label, the name of the archive folder for the previous outputs")
        if provider == "undermind":
            assert_uniform_discovery_provider(ids, provider)
        stage_archive(ids, args.label)
        record("discovery_provider", len(ids), len(ids), provider)
        fan_out("seal", job_seal, ids, args.jobs)
        fan_out("prefetch", job_prefetch, ids, args.jobs)
        if provider == "open_citation_graph":
            fan_out("discover", job_discover, ids, args.jobs)
        assert_uniform_discovery_provider(ids, provider)
        fan_out("index", _select_index_job(provider, rebuild=True), ids, args.jobs,
                lambda i: (BATCH / i / "prefetch.json").exists())
        fan_out("registry", job_registry, ids, args.jobs, lambda i: (BATCH / i / "prefetch.json").exists())
    if args.stage in ("prefetch", "all"):
        fan_out("prefetch", job_prefetch, ids, args.jobs,
                lambda i: args.force or not (BATCH / i / "prefetch.json").exists())
    if args.stage in ("discover", "all") and provider == "open_citation_graph":
        fan_out("discover", job_discover, ids, args.jobs,
                lambda i: args.force or not (BATCH / i / "discovery_dois.txt").exists())
    if args.stage in ("index", "all"):
        assert_uniform_discovery_provider(ids, provider)
        fan_out("index", _select_index_job(provider, rebuild=args.force), ids, args.jobs,
                lambda i: (args.force or not (BATCH / i / "fulltext.sqlite").exists())
                and (BATCH / i / "prefetch.json").exists())
    if args.stage in ("verify", "all"):
        stage_verify(ids, args.reverify, args.fresh_ledger)
    if args.stage in ("dashboard", "verify", "all", "prefetch", "discover", "index", "fresh"):
        stage_dashboard()
    print(f"finished in {time.time() - started:.0f} s on {args.jobs} processes (provider={provider})", flush=True)


if __name__ == "__main__":
    main()
