"""Assemble one programme's four subagent outputs and run the deterministic skill.

Reads phase_a_literature.json, phase_a_causal.json, phase_a_orthogonal.json and
phase_b_adversarial.json from the programme's artefact directory, combines them
into output/batch_25/<programme>/deep_research_bundle.json, and runs
run_from_research_bundle with live integrity checks against a single shared
online-FDR ledger.

Usage: python3 scripts/batch_25/assemble_and_run.py <fixture> <out_dir> <ledger>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from nichecompass_agent.skill_runner import run_from_research_bundle


def read(path: Path, key: str) -> list:
    if not path.exists():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, dict):
        return list(payload.get(key, []))
    return list(payload)


PHASE = {
    "phase_a_literature.json": "A1",
    "phase_a_causal.json": "A2",
    "phase_a_orthogonal.json": "A3",
    "phase_b_adversarial.json": "B",
}

# API model identifiers for the labels that the orchestrator writes into worker_cost.json
# when a worker finishes. The audit trail takes the model from that measured record, never
# from an assumption about which model a role normally uses.
MODEL_IDS = {"sonnet-5.5 high": "claude-sonnet-5-5", "opus": "claude-opus-5"}
REASONING_EFFORT = {"sonnet-5.5 high": "high"}


def worker_record(out_dir: Path, role: str) -> tuple[dict | None, int]:
    """Measured record of the worker that wrote this role's final file.

    worker_cost.json lists every worker that reported back, in the order it finished.
    A role has several entries when an earlier worker was cut off by a usage limit and a
    later one finished or redid the file; the last entry wrote the final file. Returns
    that entry (None when the cost file has no entry for the role) and the attempt count.
    """
    path = out_dir.parent / "worker_cost.json"
    if not path.exists():
        return None, 0
    workers = json.loads(path.read_text(encoding="utf-8")).get("workers", [])
    mine = [w for w in workers if w.get("programme") == out_dir.name and w.get("role") == role]
    return (mine[-1] if mine else None), len(mine)


def normalise_trace(raw: dict, out_dir: Path, filename: str, n_claims: int) -> dict:
    """Map a worker's free-form audit record onto AgentExecutionTrace.

    Everything the schema has no field for is kept verbatim under notes, so no
    worker statement is dropped. The model and the measured cost come from the
    orchestrator's own record in worker_cost.json.
    """
    known = {"agent_role", "conversation_id", "queries_executed", "notes"}
    extra = {k: v for k, v in raw.items() if k not in known and k != "phase"}
    returned = int(raw.get("claims_returned", n_claims) or 0)
    rejected = int(raw.get("claims_rejected_by_self", 0) or 0)
    phase = PHASE[filename]
    record, attempts = worker_record(out_dir, phase)
    notes = str(raw.get("notes", ""))
    notes += "\n\nWorker record: " + json.dumps(extra, ensure_ascii=False, sort_keys=True)
    if record is None:
        model_id = "unrecorded"
        notes += "\n\nOrchestrator record: no measured worker record exists for this role."
    else:
        label = str(record.get("model", ""))
        model_id = MODEL_IDS.get(label, label or "unrecorded")
        effort = f", reasoning effort {REASONING_EFFORT[label]}" if label in REASONING_EFFORT else ""
        notes += (
            f"\n\nOrchestrator record: model {model_id}{effort}. The worker that wrote the final "
            f"file used {int(record.get('tokens', 0)):,} tokens, {record.get('tool_uses', '?')} tool "
            f"calls and {record.get('duration_s', '?')} s."
        )
        if attempts > 1:
            notes += f" {attempts} attempts are recorded for this role and the last wrote the file."
        if record.get("note"):
            notes += f" Orchestrator note: {record['note']}."
    return {
        "agent_role": str(raw.get("agent_role", filename)),
        "phase": phase,
        "conversation_id": str(raw.get("conversation_id", "")),
        "model_id": model_id,
        "queries_executed": [str(q) for q in raw.get("queries_executed", [])],
        "claims_emitted": returned,
        "claims_verified": returned,
        "claims_rejected": rejected,
        "notes": notes,
    }


def run_programme(fixture_path: Path, out_dir: Path, ledger_path: Path) -> dict:
    review_path = out_dir / "claim_direction_review.json"
    adverse: dict[str, str] = {}
    if review_path.exists():
        adverse = json.loads(review_path.read_text(encoding="utf-8")).get("adverse_claim_ids", {})
    # The cross-examiner names Phase A claims whose own text contradicts the specified
    # sender, receiver, sign or direction but that the worker left as support.
    phase_b_path = out_dir / "phase_b_adversarial.json"
    if phase_b_path.exists():
        corrections = json.loads(phase_b_path.read_text(encoding="utf-8")).get("direction_corrections") or {}
        if isinstance(corrections, dict):
            for claim_id, reason in corrections.items():
                adverse.setdefault(str(claim_id), str(reason))

    # Registry claims (OmniPath, SIGNOR, Open Targets) are built from the prefetch by
    # registry_claims.py when that file exists. They are appended after the worker's
    # own causal claims so the worker's claim ids do not move. Programmes adjudicated
    # before this existed have no such file and are assembled exactly as before.
    registry_path = out_dir / "registry_claims.json"
    registry_claims = (
        json.loads(registry_path.read_text(encoding="utf-8")).get("causal_claims", [])
        if registry_path.exists()
        else []
    )
    bundle = {
        "literature_claims": read(out_dir / "phase_a_literature.json", "literature_claims"),
        "causal_claims": read(out_dir / "phase_a_causal.json", "causal_claims") + registry_claims,
        "orthogonal_claims": read(out_dir / "phase_a_orthogonal.json", "orthogonal_claims"),
        "adversarial_challenges": read(
            out_dir / "phase_b_adversarial.json", "adversarial_challenges"
        ),
        "agent_audit_trail": [],
    }
    for _name, path in [
        ("literature", out_dir / "phase_a_literature.json"),
        ("causal", out_dir / "phase_a_causal.json"),
        ("orthogonal", out_dir / "phase_a_orthogonal.json"),
        ("adversarial", out_dir / "phase_b_adversarial.json"),
    ]:
        if not path.exists():
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict) and payload.get("agent_audit_trail"):
            trail = payload["agent_audit_trail"]
            trail = trail if isinstance(trail, list) else [trail]
            n_claims = sum(len(v) for v in payload.values() if isinstance(v, list))
            for item in trail:
                bundle["agent_audit_trail"].append(
                    normalise_trace(item, out_dir.name, path.name, n_claims)
                )
        if isinstance(payload, dict):
            for key in ("protein_asymmetric_boost", "protein_corroboration_summary"):
                if key in payload:
                    bundle[key] = payload[key]

    bundle["synthesis_engine"] = "Claude research subagents (isolated, one programme each) + Deterministic Verifier"
    # The runner scores every claim as mechanism support unless told otherwise.
    # Claims whose own text reports opposite, negative or attribution-contradicting
    # evidence are marked here, from the written direction review, so they no
    # longer count toward the independent-support and primary-source floors.
    for prefix, key in (
        ("deep_lit_", "literature_claims"),
        ("deep_causal_", "causal_claims"),
        ("deep_orth_", "orthogonal_claims"),
    ):
        for idx, item in enumerate(bundle[key], start=1):
            if f"{prefix}{idx:03d}" in adverse:
                item["supports_mechanism"] = False
    (out_dir / "deep_research_bundle.json").write_text(
        json.dumps(bundle, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    dossier, paths = run_from_research_bundle(
        fixture_path,
        out_dir / "deep_research_bundle.json",
        out_dir,
        run_live_integrity_checks=True,
        fdr_ledger_path=ledger_path,
        require_de_novo_addon_programme=False,
        sealed_spec_path=out_dir / "pre_registered_spec.json",
    )

    audit = dossier.compliance_audit
    summary = {
        "programme": dossier.quadruple.programme_name,
        "niche": dossier.quadruple.niche_name,
        "verdict": dossier.overall_verdict.value,
        "reason": dossier.overall_reason,
        "spec_sha256": dossier.pre_registration_sha256,
        "depth_audit": audit.get("depth_audit", {}),
        "unverified_quotes_rejected": audit.get("unverified_quotes_rejected"),
        "claims": {
            "literature": len(bundle["literature_claims"]),
            "causal": len(bundle["causal_claims"]),
            "orthogonal": len(bundle["orthogonal_claims"]),
            "adversarial": len(bundle["adversarial_challenges"]),
        },
        "paths": paths,
    }
    (out_dir / "run_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return summary


def main() -> None:
    summary = run_programme(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
