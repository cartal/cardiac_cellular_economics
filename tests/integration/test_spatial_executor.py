"""The spatial executor on the simulated toy cohort: calibration and provenance.

The cohort carries one real programme (SPP1 from macrophages onto myofibroblast
CAFs, a genuine contact-dependent state change) and one decoy whose niche-level
rise is pure cell-type composition. A test battery that cannot tell the two
apart is decoration, so these tests assert the separation rather than the
mechanics.
"""

from __future__ import annotations

from pathlib import Path

from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.schemas import SpatialProvenanceKind
from nichecompass_agent.spatial import (
    CohortConfig,
    aggregate_statistics_from_result,
    compile_spatial_spec,
    run_spatial_test,
    simulate_cohort,
)
from nichecompass_agent.spatial.pipeline import run_spatial_tier
from nichecompass_agent.spatial.simulate import DECOY_LIGANDS, DECOY_TARGETS

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"
N_PERMUTATIONS = 199


def _cohort():
    return simulate_cohort(CohortConfig())


def _spp1_spec():
    nc_input = load_fixture(FIXTURE_PATH)
    return compile_spatial_spec(
        nc_input,
        nc_input.gene_programmes[0],
        n_permutations=N_PERMUTATIONS,
        random_seed=7,
    )


def test_simulated_cohort_is_deterministic() -> None:
    first = simulate_cohort(CohortConfig())
    second = simulate_cohort(CohortConfig())

    assert first.checksum() == second.checksum()
    assert first.counts.shape == (21_600, 199)
    assert len(set(first.donor.tolist())) == 12


def test_whole_cell_counts_carry_spillover_and_nucleus_counts_do_not() -> None:
    cohort = _cohort()
    # Spillover only ever adds signal from neighbours, so the whole-cell matrix
    # must dominate the clean nuclear one.
    assert cohort.counts.sum() > cohort.nucleus_counts.sum()


def test_real_spp1_programme_is_supported() -> None:
    result = run_spatial_test(_cohort(), _spp1_spec())
    primary = result.arms[0]

    assert result.overall_spatial_verdict == "SUPPORTED"
    assert result.gates_failed == []
    assert primary.effect > 0.0
    assert primary.empirical_p <= 0.05
    assert result.composition.intrinsic_signal_persists_after_conditioning is True


def test_composition_only_decoy_is_refuted() -> None:
    spec = _spp1_spec()
    spec.sender.ligand = DECOY_LIGANDS[0]
    spec.outcome.signature = list(DECOY_TARGETS)
    spec.seal()

    result = run_spatial_test(_cohort(), spec)

    assert result.overall_spatial_verdict == "REFUTED"
    # The decisive gate is the compositional one: the decoy's niche-level rise is
    # entirely a shift in who is present, not a change in what the receiver does.
    assert "composition_confound" in result.gates_failed
    assert "contact_effect" in result.gates_failed


def test_result_carries_the_spec_and_data_digests() -> None:
    spec = _spp1_spec()
    cohort = _cohort()
    result = run_spatial_test(cohort, spec)

    assert result.spec_sha256 == spec.canonical_sha256
    assert result.dataset_sha256 == cohort.checksum()


def test_computed_statistics_reach_the_dossier_as_computed_provenance(tmp_path: Path) -> None:
    spec = _spp1_spec()
    result = run_spatial_test(_cohort(), spec)
    stats = aggregate_statistics_from_result(result, spec)

    assert stats.spatial_provenance.kind is SpatialProvenanceKind.COMPUTED
    assert stats.spatial_provenance.spec_sha256 == spec.canonical_sha256
    assert stats.spatial_provenance.spatial_verdict == "SUPPORTED"
    assert (
        stats.composition_audit.intrinsic_signal_persists_after_conditioning
        is result.composition.intrinsic_signal_persists_after_conditioning
    )


def test_hand_written_fixture_is_marked_declared() -> None:
    nc_input = load_fixture(FIXTURE_PATH)

    assert nc_input.aggregate_statistics.spatial_provenance.kind is SpatialProvenanceKind.DECLARED


def test_spatial_tier_writes_a_fixture_whose_statistics_are_computed(tmp_path: Path) -> None:
    fixture_path, spec, result = run_spatial_tier(
        FIXTURE_PATH,
        output_dir=tmp_path,
        cohort_config=CohortConfig(),
        n_permutations=N_PERMUTATIONS,
        random_seed=7,
    )

    assert fixture_path.exists()
    assert (tmp_path / "spatial_test_spec.json").exists()
    assert (tmp_path / "spatial_test_result.json").exists()

    rebuilt = load_fixture(fixture_path)
    provenance = rebuilt.aggregate_statistics.spatial_provenance
    assert provenance.kind is SpatialProvenanceKind.COMPUTED
    assert provenance.spec_sha256 == spec.canonical_sha256
    assert provenance.spatial_verdict == result.overall_spatial_verdict


def test_spillover_is_not_tested_unless_the_specification_asks_for_it() -> None:
    """The scope assumption is that the user corrected imaging artefacts upstream."""
    spec = _spp1_spec()
    assert spec.test_segmentation_spillover is False

    result = run_spatial_test(_cohort(), spec)

    assert result.spillover.tested is False
    assert len(result.arms) == 1
    assert "segmentation_spillover" not in result.gates_passed
    assert "segmentation_spillover" not in result.gates_failed


def test_the_spillover_arms_run_when_the_specification_pre_registers_them() -> None:
    spec = _spp1_spec()
    spec.test_segmentation_spillover = True
    spec.seal()

    result = run_spatial_test(_cohort(), spec)

    assert result.spillover.tested is True
    assert [a.matrix for a in result.arms] == ["whole_cell", "nucleus_only", "neighbour_subtracted"]
    assert "segmentation_spillover" in result.gates_passed + result.gates_failed
