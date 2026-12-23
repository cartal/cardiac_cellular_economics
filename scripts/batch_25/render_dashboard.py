"""Re-render the batch dashboard from whatever is on disk.

Reads every output/batch_25/<programme>/ directory, works out each programme's
stage from which artefacts exist, totals the verdicts and integrity-gate counts,
reads the shared online-FDR ledger, and writes pipeline_live_status.html.

Usage:
  python3 scripts/batch_25/render_dashboard.py <batch_dir> <html_out> \
      [--active "batch label"] [--subagent NAME ...]
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import UTC, datetime
from pathlib import Path

from nichecompass_agent.ui_templates import (
    BatchLiveStatus,
    ProgrammeLiveRow,
    SubagentRow,
    render_batch_portfolio_status_html,
)

LABELS = {
    "hbc": "Xenium breast carcinoma",
    "nsclc": "CosMx NSCLC",
}


def programme_label(programme_dir: Path) -> str:
    brief_path = programme_dir / "research_brief.json"
    if brief_path.exists():
        brief = json.loads(brief_path.read_text(encoding="utf-8"))
        ligands = "+".join(brief.get("mediating_ligands", [])) or brief["programme_name"]
        return f"{ligands} -> {brief['receiver_cell_type']} in {brief['niche_name']}"
    return programme_dir.name


def stage_of(programme_dir: Path) -> int:
    if (programme_dir / "run_summary.json").exists():
        return 6
    if (programme_dir / "deep_research_bundle.json").exists():
        return 5
    if (programme_dir / "phase_b_adversarial.json").exists():
        return 4
    phase_a = [
        "phase_a_literature.json",
        "phase_a_causal.json",
        "phase_a_orthogonal.json",
    ]
    present = sum(1 for name in phase_a if (programme_dir / name).exists())
    if present == len(phase_a):
        return 3
    if present:
        return 2
    if (programme_dir / "pre_registered_spec.json").exists():
        return 2
    return 1


def programme_dirs(batch_dir: Path) -> list[Path]:
    """Only the numbered programme folders: _archive, portfolio and the like are not programmes."""
    return sorted(p for p in batch_dir.iterdir() if p.is_dir() and re.fullmatch(r"\d\d_.+", p.name))


ROLE_LIST = {"A1": "literature_claims", "A2": "causal_claims", "A3": "orthogonal_claims", "B": "adversarial_challenges"}


def file_state(path: Path, role: str) -> tuple[str, int | None]:
    """The state and claim count that a worker's output file itself shows, or ('', None) if absent."""
    if not path.exists():
        return "", None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "writing", None
    if data.get("status") == "partial":
        return "partial", len(data.get(ROLE_LIST[role], []))
    return "done", len(data.get(ROLE_LIST[role], []))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("batch_dir")
    parser.add_argument("html_out")
    parser.add_argument("--active", default="")
    parser.add_argument("--subagent", action="append", default=[])
    parser.add_argument("--footnote", default="")
    args = parser.parse_args()

    batch_dir = Path(args.batch_dir)
    rows: list[ProgrammeLiveRow] = []
    promote = revise = reject = 0
    retractions = snippets = unverified = 0

    for programme_dir in programme_dirs(batch_dir):
        summary_path = programme_dir / "run_summary.json"
        verdict = ""
        note = ""
        digest = ""
        brief_path = programme_dir / "research_brief.json"
        if brief_path.exists():
            digest = json.loads(brief_path.read_text(encoding="utf-8"))["spec_sha256"][:12]
        if summary_path.exists():
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            verdict = summary["verdict"]
            promote += verdict == "PROMOTE"
            revise += verdict == "REVISE"
            reject += verdict == "REJECT"
            unverified += int(summary.get("unverified_quotes_rejected") or 0)
            deficits = summary.get("depth_audit", {}).get("depth_deficits", [])
            claims = summary.get("claims", {})
            note = (
                f"{claims.get('literature', 0)} lit, {claims.get('adversarial', 0)} challenges"
                + (f"; {len(deficits)} depth deficits" if deficits else "")
            )
            integrity_path = programme_dir / "integrity_audit.json"
            if integrity_path.exists():
                integrity = json.loads(integrity_path.read_text(encoding="utf-8"))
                for gate in ("literature_gate", "orthogonal_gate"):
                    block = integrity.get(gate, {})
                    retractions += len(block.get("retracted_sources_blocked", []) or [])
                    snippets += int(block.get("snippet_only_claims_blocked") or 0)
        rows.append(
            ProgrammeLiveRow(
                programme_id=programme_dir.name.split("_")[0],
                programme_label=programme_label(programme_dir),
                stage=min(stage_of(programme_dir), 5),
                verdict=verdict,
                spec_sha256_prefix=digest,
                note=note,
            )
        )

    # Per-subagent state: the latest heartbeat per role, else the output file.
    roles = {
        "A1": "phase_a_literature.json",
        "A2": "phase_a_causal.json",
        "A3": "phase_a_orthogonal.json",
        "B": "phase_b_adversarial.json",
    }
    subagents: list[SubagentRow] = []
    for programme_dir in programme_dirs(batch_dir):
        beats: dict[str, dict] = {}
        progress = programme_dir / "progress.jsonl"
        if progress.exists():
            for line in progress.read_text(encoding="utf-8").splitlines():
                try:
                    beat = json.loads(line)
                except json.JSONDecodeError:
                    continue
                beats[beat["role"]] = beat
        for role, filename in roles.items():
            beat = beats.get(role)
            file_status, file_count = file_state(programme_dir / filename, role)
            done = file_status == "done"
            if beat is None and not file_status:
                continue
            subagents.append(SubagentRow(
                programme_id=programme_dir.name.split("_")[0],
                role=role,
                state=file_status if file_status else beat["state"],
                claims=file_count if file_count is not None else (beat or {}).get("claims"),
                note=(beat or {}).get("note", ""),
                updated=(beat or {}).get("t", ""),
            ))
    # Only show finished workers while others are still running.
    if any(r.state != "done" for r in subagents):
        subagents = [r for r in subagents if r.state != "done"] + [r for r in subagents if r.state == "done"][:6]

    # Local pipeline stages (prefetch, index, verify) written by local_pipeline.py.
    local_path = batch_dir / "local_status.json"
    local_rows: list[SubagentRow] = []
    if local_path.exists():
        for stage, info in json.loads(local_path.read_text(encoding="utf-8")).get("stages", {}).items():
            finished = info["done"] >= info["total"]  # a stage with nothing to do is finished
            local_rows.append(SubagentRow(
                programme_id="local", role=stage, state="done" if finished else "running",
                claims=info["done"], total=info["total"], note=info.get("note", ""),
                updated=info.get("updated", "")))
    unfinished_local = [r for r in local_rows if r.state != "done"]
    subagents = (unfinished_local or []) + subagents if unfinished_local else subagents + local_rows[-2:]

    ledger_path = batch_dir / "online_fdr_ledger.json"
    alpha_wealth, initial_alpha, tests = 0.025, 0.05, 0
    if ledger_path.exists():
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        alpha_wealth = float(ledger.get("current_wealth", 0.0))
        initial_alpha = float(ledger.get("initial_alpha", 0.05))
        tests = int(ledger.get("total_tests", 0))

    status = BatchLiveStatus(
        run_label="NicheCompass batch 25: live pipeline status",
        total_programmes=len(rows) or 25,
        completed=promote + revise + reject,
        active_batch_label=args.active,
        active_subagents=args.subagent,
        subagents=subagents,
        promote=promote,
        revise=revise,
        reject=reject,
        retractions_blocked=retractions,
        snippet_only_blocked=snippets,
        unverified_quotes_rejected=unverified,
        alpha_wealth=alpha_wealth,
        initial_alpha=initial_alpha,
        tests_recorded=tests,
        programmes=rows,
        footnote=args.footnote
        or "Every specification digest is sealed before its evidence is gathered. "
        "Spatial statistics in this batch are DECLARED, not computed.",
        updated_utc=datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%SZ"),
    )
    Path(args.html_out).write_text(render_batch_portfolio_status_html(status), encoding="utf-8")
    print(
        json.dumps(
            {
                "completed": status.completed,
                "promote": promote,
                "revise": revise,
                "reject": reject,
                "alpha_wealth": alpha_wealth,
                "tests": tests,
            }
        )
    )


if __name__ == "__main__":
    main()
