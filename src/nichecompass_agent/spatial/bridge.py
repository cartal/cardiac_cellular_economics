"""Put computed spatial statistics where the pipeline used to read declared ones.

The pipeline consumes ``AggregateStatistics``. Until now those values arrived as
hand-written fields in the input fixture, including the composition boolean the
adjudicator gates on. This module builds the same object from an executor
result, and stamps it with the provenance that says so, so that a dossier can
never again be read without knowing whether its spatial evidence was computed or
asserted.
"""

from __future__ import annotations

from nichecompass_agent.schemas import (
    AggregateStatistics,
    CohortSummary,
    CompositionAudit,
    ProgrammeNicheEnrichment,
    ProgressionAssociation,
    SpatialEvidenceProvenance,
    SpatialProvenanceKind,
)
from nichecompass_agent.spatial.spec import SpatialTestResult, SpatialTestSpec


def _donor_band(n: int) -> str:
    if n < 5:
        return "under_5"
    if n < 10:
        return "5_to_10"
    if n < 16:
        return "10_to_15"
    return "over_15"


def aggregate_statistics_from_result(
    result: SpatialTestResult, spec: SpatialTestSpec
) -> AggregateStatistics:
    """Build the pipeline's statistics object out of a computed result."""
    primary = next((a for a in result.arms if a.arm == "primary"), result.arms[0])

    return AggregateStatistics(
        cohort_summary=CohortSummary(
            n_donors_band=_donor_band(result.n_donors),
            donor_stage_confounding_flag=result.progression.donor_stage_confounding_flag,
            inference_mode="WITHIN_DONOR_CONTACT_CONDITIONED_MATCHED_CONTRAST",
        ),
        programme_niche_enrichment=ProgrammeNicheEnrichment(
            target_niche_vs_rest_log2fc=result.target_niche_vs_rest_log2fc,
            receiver_intrinsic_niche_de_effect=result.receiver_intrinsic_niche_de_effect,
            receiver_intrinsic_empirical_p=result.receiver_intrinsic_empirical_p,
            spatial_kernel_bandwidth_um=spec.k_microns,
        ),
        progression_association=ProgressionAssociation(
            covariate=result.progression.covariate,
            pseudobulk_spearman_rho=result.progression.pseudobulk_spearman_rho,
            pseudobulk_p_value=result.progression.pseudobulk_p_value,
            lodo_sign_consistent=result.progression.lodo_sign_consistent,
            lodo_min_rho=result.progression.lodo_min_rho,
        ),
        composition_audit=CompositionAudit(
            sccoda_sender_shift_credible=result.composition.sender_shift_credible,
            sccoda_receiver_shift_credible=result.composition.receiver_shift_credible,
            intrinsic_signal_persists_after_conditioning=(
                result.composition.intrinsic_signal_persists_after_conditioning
            ),
        ),
        spatial_provenance=SpatialEvidenceProvenance(
            kind=SpatialProvenanceKind.COMPUTED,
            spec_sha256=result.spec_sha256,
            dataset_id=result.dataset_id,
            dataset_sha256=result.dataset_sha256,
            executed_utc=result.executed_utc,
            n_cells=result.n_cells,
            n_donors=result.n_donors,
            contact_effect=primary.effect,
            contact_empirical_p=primary.empirical_p,
            spillover_tested=result.spillover.tested,
            spillover_gate_passed=result.spillover.survives_spillover_gate,
            spillover_decontaminated_retention=result.spillover.decontaminated_retention,
            moran_i=result.moran.moran_i,
            moran_empirical_p=result.moran.empirical_p,
            gates_passed=result.gates_passed,
            gates_failed=result.gates_failed,
            spatial_verdict=result.overall_spatial_verdict,
            verdict_reason=result.verdict_reason,
        ),
    )
