"""Render the reproducible live pipeline visualiser for the skin run.

Nothing here hand-authors HTML or CSS. State is read from disk, packed into
``PipelineLiveStatus``, and rendered by
``nichecompass_agent.ui_templates.render_live_pipeline_dag_html``, so the layout
is identical across chats and runs.

Two kinds of file are written:

  * ``<batch>/pipeline_live_status.html`` aggregates the four niches into the
    canonical 12-node, 5-stage DAG. A node is done when all four niches have
    reached it, running when at least one has, and flagged when a gate failed.
  * ``<batch>/<niche>/pipeline_live_status.html`` shows the same DAG for one
    niche.

Usage: python3 scripts/skin_natmed_2026/render_live_status.py <batch_dir> [--stage-note "..."]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from nichecompass_agent.ui_templates import (
    PipelineLiveStatus,
    PipelineNodeState,
    render_live_pipeline_dag_html,
)

NICHES = ["sebaceous_immune", "t_zone_like", "plasma_cell_rich", "epidermal_apchi"]
NICHE_TITLES = {
    "sebaceous_immune": "IL15+CCL19+PD-L1/2 -> T_RM in sebaceous_immune",
    "t_zone_like": "CCL19+CCL17+CCL22 -> T naive in T zone-like",
    "plasma_cell_rich": "CCL28+CCL20+pIgR -> plasma cells in plasma_cell_rich",
    "epidermal_apchi": "ICAM1 -> cDC2_MMP12hi in epidermal_APChi",
}
PHASE_A = {
    "lit": ("phase_a_literature.json", "literature_claims"),
    "causal": ("phase_a_causal.json", "causal_claims"),
    "orth": ("phase_a_orthogonal.json", "orthogonal_claims"),
}


def read_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def niche_nodes(niche_dir: Path) -> dict[str, tuple[str, str]]:
    """Return {node_id: (status, metric)} for one niche, read from its files."""
    nodes: dict[str, tuple[str, str]] = {}

    spec = read_json(niche_dir / "pre_registered_spec.json")
    brief = read_json(niche_dir / "research_brief.json")
    prefetch = read_json(niche_dir / "prefetch.json")
    summary = read_json(niche_dir / "run_summary.json")

    if spec is None:
        nodes["ingest"] = ("pending", "Queued")
        nodes["seal"] = ("pending", "Queued")
    else:
        genes = len(spec["quadruple"]["mediating_ligands"]) + len(
            spec["quadruple"]["mediating_receptors"]
        ) + len(spec["quadruple"]["downstream_de_novo_targets"])
        nodes["ingest"] = ("done", f"{genes} genes, OLS4 resolved")
        nodes["seal"] = ("done", f"sha {spec['canonical_sha256'][:10]}")

    for node_id, (filename, claim_key) in PHASE_A.items():
        data = read_json(niche_dir / filename)
        if data is None:
            nodes[node_id] = ("running" if brief else "pending", "Awaiting worker")
        elif data.get("status") == "partial":
            nodes[node_id] = ("running", f"{len(data.get(claim_key, []))} claims, partial")
        else:
            nodes[node_id] = ("done", f"{len(data.get(claim_key, []))} claims")

    adversarial = read_json(niche_dir / "phase_b_adversarial.json")
    if adversarial is None:
        nodes["adv"] = ("pending", "Awaiting Phase A")
    elif adversarial.get("status") == "partial":
        nodes["adv"] = ("running", f"{len(adversarial.get('adversarial_challenges', []))} partial")
    else:
        nodes["adv"] = ("done", f"{len(adversarial.get('adversarial_challenges', []))} challenges")

    if prefetch is None:
        nodes["ctgov"] = ("pending", "Queued")
    else:
        hits = len(prefetch.get("trials", []))
        nodes["ctgov"] = ("done" if hits == 0 else "flagged", f"{hits} stopped trials")

    if summary is None:
        for node_id in ("verify", "retract", "adj", "crate"):
            nodes[node_id] = ("pending", "Queued")
        nodes["viz"] = ("pending", "Queued")
        return nodes

    integrity = summary.get("integrity", {})
    rejected = integrity.get("unverified_quotes_rejected", 0)
    snippets = integrity.get("snippet_only_claims_blocked", 0)
    nodes["verify"] = (
        "flagged" if rejected or snippets else "done",
        f"{rejected} rejected, {snippets} snippet-only",
    )
    retracted = integrity.get("retracted_sources_blocked", [])
    nodes["retract"] = ("flagged" if retracted else "done", f"{len(retracted)} retracted")
    verdict = summary.get("verdict", "")
    nodes["adj"] = ("flagged" if verdict in {"REJECT", "REVISE"} else "done", verdict or "pending")
    crate = summary.get("ro_crate", {})
    digests = crate.get("digests_verified")
    nodes["crate"] = (
        "done" if crate.get("all_verified") else "flagged",
        f"{digests} digests" if digests is not None else "unverified",
    )
    nodes["viz"] = ("done" if summary.get("explorer_built") else "pending", "Explorer")
    return nodes


RANK = {"pending": 0, "running": 1, "flagged": 2, "done": 3}


def aggregate(per_niche: dict[str, dict[str, tuple[str, str]]]) -> list[PipelineNodeState]:
    node_ids = list(next(iter(per_niche.values())).keys())
    states: list[PipelineNodeState] = []
    for node_id in node_ids:
        statuses = [per_niche[n][node_id][0] for n in per_niche]
        done = sum(1 for s in statuses if s == "done")
        flagged = sum(1 for s in statuses if s == "flagged")
        if flagged:
            status = "flagged"
        elif done == len(statuses):
            status = "done"
        elif any(s in {"running", "done"} for s in statuses):
            status = "running"
        else:
            status = "pending"
        metric = f"{done + flagged}/{len(statuses)} niches"
        if flagged:
            metric += f", {flagged} flagged"
        states.append(PipelineNodeState(node_id=node_id, status=status, metric=metric))
    return states


def current_stage(per_niche: dict[str, dict[str, tuple[str, str]]]) -> int:
    stage_nodes = {1: ["ingest", "seal"], 2: ["lit", "causal", "orth"], 3: ["adv", "ctgov"],
                   4: ["verify", "retract", "adj", "crate"], 5: ["viz"]}
    reached = 1
    for stage, ids in sorted(stage_nodes.items()):
        if all(
            per_niche[n][i][0] in {"done", "flagged"} for n in per_niche for i in ids
        ):
            reached = min(stage + 1, 5)
        else:
            return stage
    return reached


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch_dir")
    parser.add_argument("--stage-note", default="")
    args = parser.parse_args()
    batch_dir = Path(args.batch_dir)

    per_niche = {n: niche_nodes(batch_dir / n) for n in NICHES}
    stage = current_stage(per_niche)

    verdicts = []
    for niche in NICHES:
        summary = read_json(batch_dir / niche / "run_summary.json")
        if summary and summary.get("verdict"):
            verdicts.append(f"{niche} {summary['verdict']}")
    batch_summary = (
        f"Steele 2026 skin atlas, 4 of 25 niches at full Tier 2 depth, 3 healthy safety "
        f"comparators, 18 anatomical niches held as context. "
        + ("Verdicts: " + "; ".join(verdicts) if verdicts else "No verdict adjudicated yet.")
    )

    top = PipelineLiveStatus(
        programme_label="Steele 2026 human skin pathological niches (4 niches, 16 subagents)",
        current_stage=stage,
        stage_subtitle=args.stage_note or f"Stage {stage} of 5 in progress",
        batch_summary=batch_summary,
        nodes=aggregate(per_niche),
    )
    out = batch_dir / "pipeline_live_status.html"
    out.write_text(render_live_pipeline_dag_html(top), encoding="utf-8")
    print(f"wrote {out} (stage {stage})")

    for niche in NICHES:
        nodes = [
            PipelineNodeState(node_id=node_id, status=status, metric=metric)
            for node_id, (status, metric) in per_niche[niche].items()
        ]
        summary = read_json(batch_dir / niche / "run_summary.json")
        status_obj = PipelineLiveStatus(
            programme_label=NICHE_TITLES[niche],
            current_stage=stage,
            stage_subtitle=args.stage_note or f"Stage {stage} of 5 in progress",
            batch_summary=(
                f"Verdict {summary['verdict']}." if summary and summary.get("verdict")
                else "Dedicated 4-subagent Tier 2 deep dive, no subagent shared with another niche."
            ),
            nodes=nodes,
        )
        path = batch_dir / niche / "pipeline_live_status.html"
        path.write_text(render_live_pipeline_dag_html(status_obj), encoding="utf-8")
    print(f"wrote {len(NICHES)} per-niche visualisers")


if __name__ == "__main__":
    main()
