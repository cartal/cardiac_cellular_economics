"""End-to-end integration tests for the NicheCompass LangGraph workflow."""

from __future__ import annotations

import json
from pathlib import Path

from nichecompass_agent.adjudicator import adjudicate_and_build_dossier
from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.orchestrator import run_workflow
from nichecompass_agent.orthogonal_evaluator import _offline_orthogonal_result
from nichecompass_agent.research_swarm.causal_agent import _offline_causal_claims
from nichecompass_agent.research_swarm.literature_agent import _offline_curated_literature_records
from nichecompass_agent.research_swarm.verifier import verify_challenge
from nichecompass_agent.schemas import AdversarialChallenge, Severity, Verdict

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def test_end_to_end_dry_run_produces_all_artefacts(tmp_path: Path) -> None:
    out_dir = tmp_path / "output"
    cp_db = tmp_path / "checkpoints.sqlite"
    cache_dir = tmp_path / "api_cache"

    dossier, paths = run_workflow(
        fixture_path=FIXTURE_PATH,
        output_dir=out_dir,
        checkpoint_db=cp_db,
        cache_dir=cache_dir,
        offline_mode=True,
        thread_id="test_e2e_run",
    )

    assert dossier.overall_verdict == Verdict.PROMOTE
    assert len(dossier.pre_registration_sha256) == 64

    # Verify all five deliverable files exist and are non-empty
    json_path = Path(paths["dossier_json"])
    md_path = Path(paths["dossier_md"])
    html_path = Path(paths["report_html"])
    svg_path = Path(paths["figure_svg"])
    png_path = Path(paths["figure_png"])

    assert json_path.exists() and json_path.stat().st_size > 500
    assert md_path.exists() and md_path.stat().st_size > 500
    assert html_path.exists() and "<svg" in html_path.read_text(encoding="utf-8")
    assert svg_path.exists() and "<svg" in svg_path.read_text(encoding="utf-8")
    assert png_path.exists() and png_path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"

    # Verify strict four-level hierarchy and verbatim quote verification on every node
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    niche = payload["niche"]
    assert niche["verdict"] in {"PROMOTE", "REVISE", "REJECT"}
    assert all(c["verified_substring"] for c in niche["evidence_claims"])

    receiver_nodes = [ct for ct in niche["cell_types"] if ct["programmes"]]
    assert len(receiver_nodes) == 1
    programme = receiver_nodes[0]["programmes"][0]
    assert len(programme["genes"]) == 14
    for gene in programme["genes"]:
        assert gene["verdict"] in {"PROMOTE", "REVISE", "REJECT"}
        assert len(gene["evidence_claims"]) >= 1
        assert all(c["verified_substring"] for c in gene["evidence_claims"])


def test_critical_adversarial_challenge_forces_reject_verdict() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    spec = compile_and_seal_spec(nc_input)
    lit = _offline_curated_literature_records(spec.quadruple)
    causal = _offline_causal_claims(spec.quadruple, nc_input.gene_programmes[0].prior_gene_symbols)
    orth = _offline_orthogonal_result(spec.quadruple)

    critical_passage = (
        "Randomised Phase III trial confirmed that SPP1 blockade accelerates "
        "fibrotic progression in invasive breast carcinoma."
    )
    critical_challenge = verify_challenge(
        AdversarialChallenge(
            challenge_id="adv_critical_test",
            category="clinical_failure_or_safety",
            description="Verified critical clinical contradiction.",
            severity=Severity.CRITICAL,
            source_id="PMID:00000001",
            verbatim_quote="SPP1 blockade accelerates fibrotic progression in invasive breast carcinoma.",
            source_passage=critical_passage,
        )
    )

    dossier = adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=lit,
        causal_claims=causal,
        orthogonal_result=orth,
        adversarial_challenges=[critical_challenge],
        revision_count=0,
    )
    assert dossier.overall_verdict == Verdict.REJECT
    assert "CRITICAL" in dossier.overall_reason
