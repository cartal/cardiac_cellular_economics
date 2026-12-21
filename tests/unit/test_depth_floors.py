"""Unit tests for deterministic Tier 2 depth-floor enforcement in adjudicator.py."""

from __future__ import annotations

from pathlib import Path

from nichecompass_agent.adjudicator import adjudicate_and_build_dossier
from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.orthogonal_evaluator import _offline_orthogonal_result
from nichecompass_agent.research_swarm.causal_agent import _offline_causal_claims
from nichecompass_agent.research_swarm.verifier import verify_challenge, verify_claim
from nichecompass_agent.schemas import (
    AdversarialChallenge,
    EvidenceClaim,
    Severity,
    Verdict,
)

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def _make_lit(idx: int, genes: list[str], depth: str = "abstract") -> EvidenceClaim:
    passage = f"Primary breast carcinoma study {idx} linking {', '.join(genes)} to stromal fibrosis."
    return verify_claim(
        EvidenceClaim(
            claim_id=f"lit_{idx:03d}",
            source_type="pubmed",
            source_id=f"PMID:400000{idx:02d}",
            title=f"Study {idx}",
            claim_text="Primary mechanistic claim.",
            verbatim_quote=f"Primary breast carcinoma study {idx} linking {', '.join(genes)}",
            source_passage=passage,
            retrieval_depth=depth,
            supports_mechanism=True,
            target_genes=genes,
        )
    )


def _make_adv(idx: int, category: str) -> AdversarialChallenge:
    passage = f"Adversarial evaluation {idx} assessing {category} in breast carcinoma."
    return verify_challenge(
        AdversarialChallenge(
            challenge_id=f"adv_{idx:03d}",
            category=category,
            description=f"Minor caveat {idx}.",
            severity=Severity.MINOR,
            source_id=f"PMID:500000{idx:02d}",
            verbatim_quote=f"Adversarial evaluation {idx} assessing {category}",
            source_passage=passage,
        )
    )


def test_shallow_one_pmid_bundle_is_blocked_from_promote() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    spec = compile_and_seal_spec(nc_input, enforce_tier2_depth_floors=True)
    causal = _offline_causal_claims(spec.quadruple, nc_input.gene_programmes[0].prior_gene_symbols)
    orth = _offline_orthogonal_result(spec.quadruple)

    # Shallow bundle: 1 PMID, 0 full-text XML, 1 adversarial challenge, low de novo coverage
    shallow_lit = [_make_lit(1, ["POSTN"], depth="abstract")]
    shallow_adv = [_make_adv(1, "clinical_failure_or_safety")]

    dossier = adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=shallow_lit,
        causal_claims=causal,
        orthogonal_result=orth,
        adversarial_challenges=shallow_adv,
        revision_count=0,
    )
    assert dossier.overall_verdict == Verdict.REVISE
    assert "insufficient Tier 2 research depth" in dossier.overall_reason
    deficits = dossier.compliance_audit["depth_audit"]["depth_deficits"]
    assert len(deficits) >= 3


def test_deep_bundle_satisfying_all_four_floors_reaches_promote() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    spec = compile_and_seal_spec(nc_input, enforce_tier2_depth_floors=True)
    causal = _offline_causal_claims(spec.quadruple, nc_input.gene_programmes[0].prior_gene_symbols)
    orth = _offline_orthogonal_result(spec.quadruple)

    deep_lit = [
        _make_lit(1, ["POSTN", "CTHRC1"], depth="full_text_xml"),
        _make_lit(2, ["THBS2"], depth="abstract"),
        _make_lit(3, ["INHBA"], depth="abstract"),
        _make_lit(4, ["COL11A1"], depth="abstract"),
        _make_lit(5, ["SFRP4"], depth="abstract"),
        _make_lit(6, ["SPP1", "CD44"], depth="abstract"),
    ]
    deep_adv = [
        _make_adv(1, "clinical_failure_or_safety"),
        _make_adv(2, "competing_ligand_or_bystander"),
        _make_adv(3, "cell_type_misattribution"),
        _make_adv(4, "contradictory_regulation"),
    ]

    dossier = adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=deep_lit,
        causal_claims=causal,
        orthogonal_result=orth,
        adversarial_challenges=deep_adv,
        revision_count=0,
    )
    assert dossier.overall_verdict == Verdict.PROMOTE
    assert dossier.compliance_audit["depth_audit"]["depth_deficits"] == []


def test_programme_without_de_novo_addon_genes_is_recorded_as_a_deficit() -> None:
    """An empty add-on programme must not score full de novo coverage.

    Before this gate, ``de_novo_coverage`` fell back to 1.0 when a programme had
    no add-on genes, so a fixture that declared none cleared the coverage floor
    with no evidence at all.
    """
    nc_input = load_fixture(FIXTURE_PATH)
    nc_input.gene_programmes[0].de_novo_addon_genes = []
    spec = compile_and_seal_spec(nc_input, enforce_tier2_depth_floors=True)
    causal = _offline_causal_claims(spec.quadruple, nc_input.gene_programmes[0].prior_gene_symbols)
    orth = _offline_orthogonal_result(spec.quadruple)

    deep_lit = [
        _make_lit(1, ["POSTN", "CTHRC1"], depth="full_text_xml"),
        _make_lit(2, ["THBS2"], depth="abstract"),
        _make_lit(3, ["INHBA"], depth="abstract"),
        _make_lit(4, ["COL11A1"], depth="abstract"),
        _make_lit(5, ["SFRP4"], depth="abstract"),
        _make_lit(6, ["SPP1", "CD44"], depth="abstract"),
    ]
    deep_adv = [
        _make_adv(1, "clinical_failure_or_safety"),
        _make_adv(2, "competing_ligand_or_bystander"),
        _make_adv(3, "cell_type_misattribution"),
        _make_adv(4, "contradictory_regulation"),
    ]

    dossier = adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=deep_lit,
        causal_claims=causal,
        orthogonal_result=orth,
        adversarial_challenges=deep_adv,
        revision_count=0,
    )
    audit = dossier.compliance_audit["depth_audit"]
    assert audit["de_novo_gene_coverage_ratio"] is None
    assert any("no de novo add-on genes" in d for d in audit["depth_deficits"])
    assert dossier.overall_verdict == Verdict.REVISE
