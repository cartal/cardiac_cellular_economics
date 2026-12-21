"""Pre-registered, hashed specification for an executable spatial test.

This is the artefact the reports call the prediction compiler's output. It is a
typed description of a test that is sealed with a SHA-256 digest *before* any
cohort data is touched, so that the test cannot be edited once its result is
known. The executor refuses to run a specification whose digest does not match
its contents, and stamps the digest onto every result it emits.

Nothing in this module reads a cohort. It describes a test; it does not run one.
"""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field


class ContactDefinition(StrEnum):
    """How a receiver cell is judged to be in contact with a sender cell."""

    WITHIN_K_MICRONS = "within_k_microns"
    SEGMENTATION_ADJACENT = "segmentation_adjacent"


class MatchingMethod(StrEnum):
    """How non-contacting control cells are matched to contacting cells."""

    MAHALANOBIS_NEAREST_NEIGHBOUR = "mahalanobis_nearest_neighbour"
    NONE = "none"


class NullModel(StrEnum):
    """The permutation null used for the contact-conditioned contrast.

    ``WITHIN_DONOR_DENSITY_STRATIFIED`` permutes the contact label inside strata
    of local cell density, within one donor and one niche. Stratifying by donor
    matters as much as the density term: cells from one individual are not
    independent, and a null that moves labels across donors treats them as
    though they were, which is the pseudo-replication the best practices book
    warns inflates the false discovery rate. The density term matters because a
    plain label permutation on a fixed graph controls global abundance but not
    local density, so two cell types sharing a compartment can score as
    interacting with no affinity at all.
    """

    WITHIN_DONOR_DENSITY_STRATIFIED = "within_donor_density_stratified"
    WITHIN_NICHE_LABEL_PERMUTATION = "within_niche_label_permutation"


class DecontaminationArm(StrEnum):
    """Which spillover-control matrix the sensitivity arm is run on."""

    NONE = "none"
    NUCLEUS_ONLY = "nucleus_only"
    NEIGHBOUR_SUBTRACTION = "neighbour_subtraction"


class ReceiverSpec(BaseModel):
    cell_type: str
    n_min_per_donor: int = Field(default=50, ge=1)


class PseudobulkSpec(BaseModel):
    """Floors for a per-donor pseudobulk sample.

    The single-cell best practices book gives a commonly used guideline of at
    least 10 cells and 1,000 total counts per pseudobulk sample, and says plainly
    that the thresholds are dataset-specific. They are pre-registered here rather
    than chosen after the fact.
    """

    min_cells_per_sample: int = Field(default=10, ge=1)
    min_total_counts_per_sample: int = Field(default=1000, ge=0)
    min_samples: int = Field(default=4, ge=3)


class GeneFilterSpec(BaseModel):
    """Which genes are eligible to be scored.

    Filtering is done per cell type, as the best practices book recommends, so
    that genes detected in almost no cell of the receiver type cannot drag the
    rank score around.
    """

    min_prop_cells_detected: float = Field(default=0.10, ge=0.0, le=1.0)
    min_total_count: int = Field(default=15, ge=0)


class CompositionSpec(BaseModel):
    """How the compositional differential abundance test is set up.

    Cell-type proportions sum to one, so one type rising makes the others appear
    to fall; a univariate test on raw proportions reports those induced shifts as
    real. A reference is needed for a unique solution, so the reference cell type
    is named in the specification before the test is run, and it should be a type
    believed not to change.
    """

    model: Literal["dirichlet_multinomial"] = "dirichlet_multinomial"
    reference_cell_type: str
    credible_mass: float = Field(default=0.95, gt=0.5, lt=1.0)
    n_posterior_draws: int = Field(default=4000, ge=500)


class SenderSpec(BaseModel):
    cell_type: str
    ligand: str
    ligand_high_rule: str = "top_tercile_within_donor"


class MatchingSpec(BaseModel):
    method: MatchingMethod = MatchingMethod.MAHALANOBIS_NEAREST_NEIGHBOUR
    covariates: list[str] = Field(
        default_factory=lambda: ["local_cell_density", "receiver_baseline_pc1", "total_counts"]
    )
    max_standardised_distance: float = 1.0


class OutcomeSpec(BaseModel):
    signature: list[str]
    scorer: Literal["scaled_rank_mean"] = "scaled_rank_mean"


class ThresholdSpec(BaseModel):
    effect_min: float = 0.10
    p_max: float = 0.05
    spillover_retention_min: float = 0.50
    moran_p_max: float = 0.05
    lodo_min_abs_rho: float = 0.20
    # Share of contributing donors that must show the effect in the same
    # direction. Requiring every donor to agree is too strict for a cohort of
    # any size: one donor with few receiver cells flips the sign on noise.
    min_donor_sign_agreement: float = 0.75


class SpatialTestSpec(BaseModel):
    """A single executable spatial test, sealed before execution."""

    spec_version: str = "1.0.0"
    created_utc: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat(timespec="seconds")
    )
    programme_name: str
    niche: str
    covariate: str
    receiver: ReceiverSpec
    sender: SenderSpec
    contact_definition: ContactDefinition = ContactDefinition.WITHIN_K_MICRONS
    k_microns: float = 30.0
    contrast: str = "contact vs matched non-contact receiver cells, same donor and niche"
    matching: MatchingSpec = Field(default_factory=MatchingSpec)
    statistic: Literal["within_donor_paired_difference"] = "within_donor_paired_difference"
    null_model: NullModel = NullModel.WITHIN_DONOR_DENSITY_STRATIFIED
    n_permutations: int = Field(default=999, ge=99)
    outcome: OutcomeSpec
    gene_filter: GeneFilterSpec = Field(default_factory=GeneFilterSpec)
    pseudobulk: PseudobulkSpec = Field(default_factory=PseudobulkSpec)
    composition: CompositionSpec
    threshold: ThresholdSpec = Field(default_factory=ThresholdSpec)
    # Segmentation spillover, 3D z-plane overlap and ambient background are the
    # user's to correct upstream, before ingestion. The skill trusts that
    # correction and does not re-derive it. Set this to True only when running on
    # raw, uncorrected data; it then adds the nucleus-only and decontamination
    # arms and gates on how much of the contact effect survives.
    # A single tissue section has no progression axis. Pre-register this as
    # False rather than invent a covariate from the data, which would turn the
    # progression gate into a composition test in disguise.
    test_progression_association: bool = True
    test_segmentation_spillover: bool = False
    nucleus_only_sensitivity: bool = True
    decontamination_arm: DecontaminationArm = DecontaminationArm.NEIGHBOUR_SUBTRACTION
    random_seed: int = 0
    canonical_sha256: str = ""

    def canonical_json(self) -> str:
        """Deterministic canonical JSON of the specification, digest excluded."""
        payload = self.model_dump(mode="json", exclude={"canonical_sha256"})
        return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)

    def compute_canonical_sha256(self) -> str:
        return hashlib.sha256(self.canonical_json().encode("utf-8")).hexdigest()

    def seal(self) -> SpatialTestSpec:
        """Seal the specification with its digest. Call this before execution."""
        self.canonical_sha256 = self.compute_canonical_sha256()
        return self

    def verify_hash(self) -> bool:
        if not self.canonical_sha256:
            return False
        return self.canonical_sha256 == self.compute_canonical_sha256()


class SpecDriftError(RuntimeError):
    """Raised when a specification was edited after it was sealed."""


def assert_sealed(spec: SpatialTestSpec) -> None:
    """Refuse to proceed unless the specification still matches its digest."""
    if not spec.canonical_sha256:
        raise SpecDriftError(
            "Specification is unsealed. Call seal() before execution so that the test "
            "cannot be edited once its result is known."
        )
    if not spec.verify_hash():
        raise SpecDriftError(
            f"Specification digest mismatch: sealed as {spec.canonical_sha256[:16]} but its "
            f"contents now hash to {spec.compute_canonical_sha256()[:16]}. The test was edited "
            "after sealing; record the change as a new, separately sealed specification."
        )


class ArmResult(BaseModel):
    """One contact-conditioned contrast, on one expression matrix."""

    arm: str
    matrix: str
    n_contact: int
    n_matched_control: int
    effect: float
    effect_ci_low: float
    effect_ci_high: float
    empirical_p: float
    n_donors_contributing: int
    donor_sign_agreement: float
    donor_sign_consistent: bool
    notes: str = ""


class CompositionResult(BaseModel):
    """Whether the niche-level signal is a composition shift or a state change.

    The abundance terms are log-fold changes of a Dirichlet-multinomial model
    against the named reference cell type, with a posterior credible interval,
    rather than a univariate test on raw proportions.
    """

    reference_cell_type: str
    sender_log2_fold_change: float
    sender_ci_low: float
    sender_ci_high: float
    sender_shift_credible: bool
    receiver_log2_fold_change: float
    receiver_ci_low: float
    receiver_ci_high: float
    receiver_shift_credible: bool
    niche_level_effect: float
    matched_within_cell_type_effect: float
    variance_explained_by_composition: float
    intrinsic_signal_persists_after_conditioning: bool
    verdict_reason: str


class SpilloverResult(BaseModel):
    """Whether the contact effect survives removal of transcript spillover.

    When `tested` is False the arms were not run: segmentation spillover is
    assumed to have been corrected upstream, as the architecture states, and
    every other field is a placeholder that nothing gates on.
    """

    tested: bool = True
    whole_cell_effect: float
    nucleus_only_effect: float = 0.0
    decontaminated_effect: float = 0.0
    nucleus_only_retention: float = 0.0
    decontaminated_retention: float = 0.0
    spillover_index: float = 0.0
    survives_spillover_gate: bool = True
    verdict_reason: str


class MoranResult(BaseModel):
    moran_i: float
    moran_i_z: float
    empirical_p: float
    null_model: str
    exceeds_composition_matched_null: bool


class ProgressionResult(BaseModel):
    tested: bool = True
    covariate: str
    n_donors: int = 0
    n_donors_dropped_by_floor: int = 0
    pseudobulk_spearman_rho: float = 0.0
    pseudobulk_p_value: float = 1.0
    lodo_sign_consistent: bool = True
    lodo_min_rho: float = 0.0
    donor_stage_confounding_flag: bool = False
    not_tested_reason: str = ""


class SpatialTestResult(BaseModel):
    """Everything the executor computed, stamped with the sealed specification."""

    spec_sha256: str
    programme_name: str
    niche: str
    executed_utc: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat(timespec="seconds")
    )
    dataset_id: str
    dataset_sha256: str
    n_cells: int
    n_donors: int
    arms: list[ArmResult]
    composition: CompositionResult
    spillover: SpilloverResult
    moran: MoranResult
    progression: ProgressionResult
    target_niche_vs_rest_log2fc: float
    receiver_intrinsic_niche_de_effect: float
    receiver_intrinsic_empirical_p: float
    gates_passed: list[str]
    gates_failed: list[str]
    overall_spatial_verdict: Literal["SUPPORTED", "WEAK", "REFUTED"]
    verdict_reason: str
