"""The adjudicator must act on computed spatial evidence, not declared numbers."""

from __future__ import annotations

import copy
from pathlib import Path

from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.schemas import SpatialProvenanceKind, Verdict

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def _computed_input(**overrides):
    """A fixture whose spatial statistics claim to have been computed."""
    nc_input = copy.deepcopy(load_fixture(FIXTURE_PATH))
    prov = nc_input.aggregate_statistics.spatial_provenance
    prov.kind = SpatialProvenanceKind.COMPUTED
    prov.dataset_id = "nc_toy_xenium_like_v1"
    prov.dataset_sha256 = "a" * 64
    prov.spec_sha256 = "b" * 64
    prov.n_cells = 21_600
    prov.n_donors = 12
    prov.contact_effect = 0.39
    prov.contact_empirical_p = 0.001
    prov.spillover_tested = False
    prov.spillover_gate_passed = True
    prov.spillover_decontaminated_retention = 0.99
    prov.moran_i = 0.0131
    prov.moran_empirical_p = 0.005
    prov.gates_passed = ["contact_effect", "segmentation_spillover"]
    prov.gates_failed = []
    prov.spatial_verdict = "SUPPORTED"
    for key, value in overrides.items():
        setattr(prov, key, value)
    return nc_input


def test_declared_statistics_are_named_as_declared_in_the_evidence_passage() -> None:
    from nichecompass_agent.adjudicator import _cohort_evidence_claim

    nc_input = load_fixture(FIXTURE_PATH)
    claim = _cohort_evidence_claim(nc_input, nc_input.gene_programmes[0])

    assert "declared in the input file" in claim.source_passage
    assert "no spatial test was executed" in claim.source_passage


def test_computed_statistics_carry_their_digests_into_the_evidence_passage() -> None:
    from nichecompass_agent.adjudicator import _cohort_evidence_claim

    nc_input = _computed_input()
    claim = _cohort_evidence_claim(nc_input, nc_input.gene_programmes[0])

    assert "nc_toy_xenium_like_v1" in claim.source_passage
    assert "a" * 16 in claim.source_passage
    assert "b" * 16 in claim.source_passage
    assert "segmentation spillover assumed corrected upstream" in claim.source_passage


def _dossier(nc_input):
    from nichecompass_agent.adjudicator import adjudicate_and_build_dossier
    from nichecompass_agent.orthogonal_evaluator import _offline_orthogonal_result
    from nichecompass_agent.research_swarm.causal_agent import _offline_causal_claims

    spec = compile_and_seal_spec(nc_input)
    causal = _offline_causal_claims(
        spec.quadruple, nc_input.gene_programmes[0].prior_gene_symbols
    )
    return adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=[],
        causal_claims=causal,
        orthogonal_result=_offline_orthogonal_result(spec.quadruple),
        adversarial_challenges=[],
        revision_count=0,
    )


def test_an_untested_spillover_gate_cannot_reject() -> None:
    """The scope assumption is that imaging artefacts were corrected upstream.

    A provenance record that says spillover was not tested must not be read as a
    spillover failure, whatever the placeholder fields hold.
    """
    nc_input = _computed_input(
        spillover_tested=False,
        spillover_gate_passed=False,
        spillover_decontaminated_retention=0.0,
    )
    dossier = _dossier(nc_input)

    assert dossier.overall_verdict is not Verdict.REJECT
    assert "segmentation spillover" not in dossier.overall_reason


def test_a_failed_spillover_gate_rejects_when_it_was_actually_tested() -> None:
    nc_input = _computed_input(
        spillover_tested=True,
        spillover_gate_passed=False,
        spillover_decontaminated_retention=0.18,
        gates_failed=["segmentation_spillover"],
        spatial_verdict="REFUTED",
    )
    dossier = _dossier(nc_input)

    assert dossier.overall_verdict is Verdict.REJECT
    assert "segmentation spillover" in dossier.overall_reason


def test_the_same_fixture_with_a_passing_spillover_gate_is_not_rejected() -> None:
    dossier = _dossier(_computed_input())

    assert dossier.overall_verdict is not Verdict.REJECT
