"""The deterministic half of the batch, run on every core. No model tokens.

Stages
  prefetch   OmniPath, SIGNOR, Open Targets, ClinicalTrials.gov, Europe PMC per
             programme, and the compact digest a worker reads first
  index      download open-access full text for every candidate paper and build
             the local sentence index a worker searches (passages.py)
  verify     assemble each programme whose four Phase A/B files exist and run the
             deterministic verifier and adjudicator against the one shared
             online-FDR ledger, in programme order, so the ledger is reproducible
  dashboard  rewrite pipeline_live_status.html from whatever is on disk
  all        prefetch, index, verify, dashboard

Programmes are independent for prefetch and index, so those stages fan out over
a process pool sized to the machine (os.process_cpu_count()), with threads
inside each process for the network waits. The verifier is sequential on
purpose: the online-FDR test order is part of the result.

  uv run python scripts/batch_25/local_pipeline.py all
  uv run python scripts/batch_25/local_pipeline.py prefetch --only 06,07 --jobs 2
  uv run python scripts/batch_25/local_pipeline.py verify --only 06
"""

from __future__ import annotations

import argparse
import json
import os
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


def job_index(pid: str, rebuild: bool = False) -> dict:
    from passages import build
    started = time.time()
    counts = build(BATCH / pid, maximum=80, threads=8, rebuild=rebuild)
    return {"programme": pid, "seconds": round(time.time() - started, 1), **counts}


def job_index_rebuild(pid: str) -> dict:
    return job_index(pid, rebuild=True)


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
            if all((BATCH / i / f).exists() for f in PHASE_FILES)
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
    parser.add_argument("stage", choices=["prefetch", "index", "verify", "dashboard", "all", "status"])
    parser.add_argument("--only", help="comma-separated programme numbers, for example 06,07")
    parser.add_argument("--jobs", type=int, default=cores(), help=f"processes (default: all {cores()} cores)")
    parser.add_argument("--force", action="store_true", help="redo prefetch and index even if their output exists")
    parser.add_argument("--reverify", action="store_true", help="adjudicate again (needs --fresh-ledger)")
    parser.add_argument("--fresh-ledger", action="store_true", help="back up and rebuild the online-FDR ledger")
    args = parser.parse_args()
    ids = programme_ids(args.only)

    if args.stage == "status":
        print(json.dumps(json.loads(STATUS.read_text()) if STATUS.exists() else {}, indent=1))
        return
    started = time.time()
    if args.stage in ("prefetch", "all"):
        fan_out("prefetch", job_prefetch, ids, args.jobs,
                lambda i: args.force or not (BATCH / i / "prefetch.json").exists())
    if args.stage in ("index", "all"):
        fan_out("index", job_index_rebuild if args.force else job_index, ids, args.jobs,
                lambda i: (args.force or not (BATCH / i / "fulltext.sqlite").exists())
                and (BATCH / i / "prefetch.json").exists())
    if args.stage in ("verify", "all"):
        stage_verify(ids, args.reverify, args.fresh_ledger)
    if args.stage in ("dashboard", "verify", "all", "prefetch", "index"):
        stage_dashboard()
    print(f"finished in {time.time() - started:.0f} s on {args.jobs} processes", flush=True)


if __name__ == "__main__":
    main()
