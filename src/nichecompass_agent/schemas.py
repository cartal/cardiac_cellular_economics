"""Strict Pydantic v2 schemas for NicheCompass hypotheses, evidence, and dossiers.

All models enforce typed data contracts across the LangGraph state machine,
including canonical JSON SHA-256 pre-registration hashing, deterministic
verbatim-quote provenance, and the strict Niche -> Cell Type -> Programme -> Gene
hierarchy.
"""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class CircularityFlag(StrEnum):
    """Provenance tag preventing circular validation against NicheCompass priors."""

    PRIOR_MASKED = "PRIOR_MASKED"
    PRUNED_PRIOR = "PRUNED_PRIOR"
    DE_NOVO_UNMASKED = "DE_NOVO_UNMASKED"
    PRIOR_RECOVERY = "PRIOR_RECOVERY"


class Verdict(StrEnum):
    """Rule-bound adjudication outcome."""

    PROMOTE = "PROMOTE"
    REVISE = "REVISE"
    REJECT = "REJECT"


class Severity(StrEnum):
    """Severity rating for adversarial falsification challenges."""

    CRITICAL = "CRITICAL"
    MAJOR = "MAJOR"
    MINOR = "MINOR"


class HypothesisTier(StrEnum):
    """Priority tier for synthesised target hypotheses (no hard filtering)."""

    T1 = "T1"
    T2 = "T2"
    T3 = "T3"


class SpotPolarity(StrEnum):
    """Whether an evidence finding represents a strong spot or weak spot."""

    STRONG_SPOT = "STRONG_SPOT"
    WEAK_SPOT = "WEAK_SPOT"


# ---------------------------------------------------------------------------
# NicheCompass Input Fixture Models
# ---------------------------------------------------------------------------


class FixtureMetadata(BaseModel):
    fixture_id: str
    reference_origin: str
    platform: str
    nichecompass_version: str
    upstream_artefacts_status: str
    sdc_airlock_status: str


class DiseaseIndication(BaseModel):
    label: str
    mondo_id: str
    efo_id: str
    tissue_uberon_id: str


class ProgressionCovariate(BaseModel):
    name: str
    scale: str
    direction: str


class NicheMetadata(BaseModel):
    niche_id: str
    niche_name: str
    disease_indication: DiseaseIndication
    progression_covariate: ProgressionCovariate


class CellTypeComposition(BaseModel):
    cell_type: str
    cell_ontology_id: str
    proportion_in_niche: float = Field(ge=0.0, le=1.0)
    mean_cells_per_donor_niche: int = Field(ge=0)
    primary_spatial_neighbours: list[str] = Field(default_factory=list)


class ProgrammeGeneMember(BaseModel):
    symbol: str
    ensembl_id: str
    nichecompass_role: str
    decoder_weight: float
    circularity_flag: CircularityFlag


class NicheCompassGeneProgramme(BaseModel):
    programme_name: str
    programme_type: str
    prior_mask_sources: list[str]
    candidate_sender_cell_type: str
    candidate_receiver_cell_type: str
    prior_masked_genes: list[ProgrammeGeneMember]
    de_novo_addon_genes: list[ProgrammeGeneMember]

    @property
    def all_gene_symbols(self) -> list[str]:
        return [g.symbol for g in self.prior_masked_genes] + [
            g.symbol for g in self.de_novo_addon_genes
        ]

    @property
    def prior_gene_symbols(self) -> set[str]:
        return {g.symbol.upper() for g in self.prior_masked_genes}

    @property
    def de_novo_gene_symbols(self) -> set[str]:
        return {g.symbol.upper() for g in self.de_novo_addon_genes}


class CohortSummary(BaseModel):
    n_donors_band: str
    donor_stage_confounding_flag: bool
    inference_mode: str


class ProgrammeNicheEnrichment(BaseModel):
    target_niche_vs_rest_log2fc: float
    receiver_intrinsic_niche_de_effect: float
    receiver_intrinsic_empirical_p: float
    spatial_kernel_bandwidth_um: float


class ProgressionAssociation(BaseModel):
    covariate: str
    pseudobulk_spearman_rho: float
    pseudobulk_p_value: float
    lodo_sign_consistent: bool
    lodo_min_rho: float


class CompositionAudit(BaseModel):
    sccoda_sender_shift_credible: bool
    sccoda_receiver_shift_credible: bool
    intrinsic_signal_persists_after_conditioning: bool


class SpatialProvenanceKind(StrEnum):
    """Where a dossier's spatial numbers came from.

    ``DECLARED`` means the values were written into the input file by a person
    and nothing in this repository recomputed them. ``COMPUTED`` means a sealed
    specification was executed against a named cohort and these are its results.
    A dossier should never be read without knowing which it is.
    """

    DECLARED = "DECLARED"
    COMPUTED = "COMPUTED"


class SpatialEvidenceProvenance(BaseModel):
    """The audit record for the spatial tier of a dossier."""

    kind: SpatialProvenanceKind = SpatialProvenanceKind.DECLARED
    spec_sha256: str = ""
    dataset_id: str = ""
    dataset_sha256: str = ""
    executed_utc: str = ""
    n_cells: int = 0
    n_donors: int = 0
    contact_effect: float = 0.0
    contact_empirical_p: float = 1.0
    spillover_tested: bool = False
    spillover_gate_passed: bool = False
    spillover_decontaminated_retention: float = 0.0
    moran_i: float = 0.0
    moran_empirical_p: float = 1.0
    gates_passed: list[str] = Field(default_factory=list)
    gates_failed: list[str] = Field(default_factory=list)
    spatial_verdict: str = "DECLARED_NOT_COMPUTED"
    verdict_reason: str = (
        "No spatial test was executed. These values were declared in the input file."
    )


class AggregateStatistics(BaseModel):
    cohort_summary: CohortSummary
    programme_niche_enrichment: ProgrammeNicheEnrichment
    progression_association: ProgressionAssociation
    composition_audit: CompositionAudit
    spatial_provenance: SpatialEvidenceProvenance = Field(
        default_factory=SpatialEvidenceProvenance
    )


class NormalisedOntologyTerm(BaseModel):
    input_id: str
    ontology: str
    iri: str
    label: str
    synonyms: list[str] = Field(default_factory=list)
    normalisation_source: str = "EMBL-EBI OLS4"


class NicheCompassInput(BaseModel):
    fixture_metadata: FixtureMetadata
    niche_metadata: NicheMetadata
    cellular_composition: list[CellTypeComposition]
    gene_programmes: list[NicheCompassGeneProgramme]
    aggregate_statistics: AggregateStatistics
    normalised_efo: NormalisedOntologyTerm | None = None
    normalised_mondo: NormalisedOntologyTerm | None = None


# ---------------------------------------------------------------------------
# Mechanistic Quadruple & Pre-Registration Models
# ---------------------------------------------------------------------------


class DirectedMechanismQuadruple(BaseModel):
    """Directed cell-type-resolved mechanistic unit."""

    quadruple_id: str
    niche_name: str
    programme_name: str
    sender_cell_type: str
    mediating_ligands: list[str]
    mediating_receptors: list[str]
    receiver_cell_type: str
    downstream_prior_targets: list[str]
    downstream_de_novo_targets: list[str]
    disease_label: str
    disease_efo_id: str
    disease_mondo_id: str
    revision_number: int = 0
    revision_notes: str = ""

    @property
    def all_downstream_genes(self) -> list[str]:
        return list(dict.fromkeys(self.downstream_prior_targets + self.downstream_de_novo_targets))

    @property
    def all_programme_genes(self) -> list[str]:
        return list(
            dict.fromkeys(
                self.mediating_ligands
                + self.mediating_receptors
                + self.downstream_prior_targets
                + self.downstream_de_novo_targets
            )
        )


class PreRegisteredTestSpec(BaseModel):
    """Immutable pre-registered test specification sealed with a SHA-256 digest."""

    spec_version: str = "1.0.0"
    created_utc: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat(timespec="seconds")
    )
    quadruple: DirectedMechanismQuadruple
    niche_scope: str
    spatial_kernel_bandwidths_um: list[float] = Field(default_factory=lambda: [15.0, 30.0, 50.0])
    primary_estimand: str = "receiver_intrinsic_niche_de_effect"
    min_independent_literature_claims: int = 2
    min_orthogonal_programme_hits: int = 1
    min_unique_primary_pmids: int = 6
    min_de_novo_gene_coverage: float = 0.75
    require_de_novo_addon_programme: bool = True
    min_adversarial_challenges_audited: int = 4
    min_full_text_sources: int = 1
    enforce_tier2_depth_floors: bool = True
    require_verbatim_quotes: bool = True
    allow_prior_recovery_as_independent: bool = False
    critical_challenge_rejects: bool = True
    max_revision_cycles: int = 2
    online_fdr_alpha: float = 0.05
    canonical_sha256: str = ""

    def canonical_json(self) -> str:
        """Return deterministic canonical JSON excluding the digest field itself."""
        payload = self.model_dump(mode="json", exclude={"canonical_sha256"})
        return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)

    def compute_canonical_sha256(self) -> str:
        """Compute the SHA-256 hex digest of the canonical specification JSON."""
        return hashlib.sha256(self.canonical_json().encode("utf-8")).hexdigest()

    def seal(self) -> PreRegisteredTestSpec:
        """Seal this specification in place with its canonical SHA-256 hash."""
        self.canonical_sha256 = self.compute_canonical_sha256()
        return self

    def verify_hash(self) -> bool:
        """Verify that canonical_sha256 matches the current specification fields."""
        if not self.canonical_sha256:
            return False
        return self.canonical_sha256 == self.compute_canonical_sha256()


# ---------------------------------------------------------------------------
# Evidence, Adversarial Challenge, and Orthogonal Evaluation Models
# ---------------------------------------------------------------------------


class EvidenceClaim(BaseModel):
    """Single piece of mechanistic or cohort evidence backed by a verbatim quote."""

    claim_id: str
    source_type: str
    source_id: str
    title: str = ""
    claim_text: str
    verbatim_quote: str
    source_passage: str = ""
    verified_substring: bool = False
    circularity_flag: CircularityFlag | None = None
    supports_mechanism: bool = True
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    retrieval_depth: str = "abstract"
    retracted: bool = False
    snippet_only_blocked: bool = False
    target_genes: list[str] = Field(default_factory=list)
    target_cell_types: list[str] = Field(default_factory=list)


class WeakEvidenceLink(BaseModel):
    """Explicit linkage from an adversarial challenge to a weak main-research claim."""

    target_claim_id: str
    target_source_id: str
    weakness_type: str
    critique_summary: str


class AdversarialChallenge(BaseModel):
    """Targeted falsification challenge backed by a verified verbatim quote."""

    challenge_id: str
    category: str
    description: str
    severity: Severity
    source_id: str
    verbatim_quote: str
    source_passage: str = ""
    verified_substring: bool = False
    suggested_revision: str = ""
    targeted_weak_claims: list[WeakEvidenceLink] = Field(default_factory=list)


class WorkerDelegationContract(BaseModel):
    """Executable contract constraining a research subagent's scope and tools."""

    objective: str
    allowed_sources: list[str] = Field(default_factory=list)
    excluded_sources: list[str] = Field(default_factory=list)
    max_tool_calls: int = 12
    era_stratified_retrieval: bool = True


class AgentExecutionTrace(BaseModel):
    """Reproducibility and audit record for a single research subagent run."""

    agent_role: str
    phase: str
    conversation_id: str = ""
    model_id: str = "Antigravity Gemini"
    prompt_sha256: str = ""
    delegation_contract: WorkerDelegationContract | None = None
    queries_executed: list[str] = Field(default_factory=list)
    claims_emitted: int = 0
    claims_verified: int = 0
    claims_rejected: int = 0
    notes: str = ""


class OrthogonalEvaluationResult(BaseModel):
    """Programme-as-unit evaluation across transcriptomic and proteomic atlases."""

    programme_name: str
    evaluated_genes: list[str]
    de_novo_genes_evaluated: list[str]
    rummagene_hits: list[dict[str, Any]] = Field(default_factory=list)
    rummageo_hits: list[dict[str, Any]] = Field(default_factory=list)
    l2s2_hits: list[dict[str, Any]] = Field(default_factory=list)
    humanbase_coexpression_score: float | None = None
    hpa_protein_corroboration: dict[str, Any] = Field(default_factory=dict)
    paxdb_protein_abundance: dict[str, Any] = Field(default_factory=dict)
    protein_asymmetric_boost: bool = False
    protein_absence_caveat: str = ""
    orthogonal_claims: list[EvidenceClaim] = Field(default_factory=list)
    overall_programme_corroborated: bool = False


# ---------------------------------------------------------------------------
# Strict Hierarchical Dossier Models (Niche -> Cell Type -> Programme -> Gene)
# ---------------------------------------------------------------------------


class GeneNode(BaseModel):
    symbol: str
    ensembl_id: str
    nichecompass_role: str
    decoder_weight: float
    circularity_flag: CircularityFlag
    verdict: Verdict
    verdict_reason: str
    evidence_claims: list[EvidenceClaim]


class ProgrammeNode(BaseModel):
    programme_name: str
    programme_type: str
    verdict: Verdict
    verdict_reason: str
    evidence_claims: list[EvidenceClaim]
    genes: list[GeneNode]


class CellTypeNode(BaseModel):
    cell_type: str
    cell_ontology_id: str
    role_in_mechanism: str
    proportion_in_niche: float
    verdict: Verdict
    verdict_reason: str
    evidence_claims: list[EvidenceClaim]
    programmes: list[ProgrammeNode] = Field(default_factory=list)


class NicheNode(BaseModel):
    niche_id: str
    niche_name: str
    disease_label: str
    disease_efo_id: str
    disease_mondo_id: str
    verdict: Verdict
    verdict_reason: str
    evidence_claims: list[EvidenceClaim]
    cell_types: list[CellTypeNode]


class HierarchicalDossier(BaseModel):
    """Complete adjudicated target hypothesis dossier."""

    dossier_id: str
    generated_utc: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat(timespec="seconds")
    )
    pre_registration_sha256: str
    revision_count: int
    overall_verdict: Verdict
    overall_reason: str
    quadruple: DirectedMechanismQuadruple
    niche: NicheNode
    orthogonal_evaluation: OrthogonalEvaluationResult
    adversarial_challenges: list[AdversarialChallenge]
    compliance_audit: dict[str, Any] = Field(default_factory=dict)


# ---------------------------------------------------------------------------
# BioRender-Style Mechanism Figure Specification
# ---------------------------------------------------------------------------


class MechanismFigureSpec(BaseModel):
    """Visual specification passed to the BioRender-style SVG/PNG renderer."""

    title: str
    niche_name: str
    disease_label: str
    disease_ids: str
    overall_verdict: Verdict
    pre_registration_hash_short: str
    cellular_composition: list[dict[str, Any]]
    sender_cell_type: str
    receiver_cell_type: str
    ligands: list[str]
    receptors: list[str]
    prior_downstream_genes: list[str]
    de_novo_downstream_genes: list[str]
    evidence_badges: list[str]
    adversarial_caveats: list[str]
    cohort_summary_line: str
    spatial_summary_lines: list[str] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# Tiered Multi-Programme Target Hypothesis Synthesis Models (T1H1, T2H1, T3H1)
# ---------------------------------------------------------------------------


class CommunityCellRole(BaseModel):
    """Role of a specific cell type inside a NicheCompass spatial community."""

    cell_type: str
    cell_ontology_id: str
    proportion_in_niche: float = Field(ge=0.0, le=1.0)
    mean_cells_per_donor_niche: int = Field(ge=0, default=0)
    mechanistic_role: str
    primary_spatial_neighbours: list[str] = Field(default_factory=list)
    active_genes_in_cell_type: list[str] = Field(default_factory=list)
    evidence_note: str = ""


class NicheCommunityContext(BaseModel):
    """Spatial community and resident cell architecture grounding a hypothesis."""

    niche_id: str
    niche_name: str
    disease_label: str
    disease_mondo_id: str
    disease_efo_id: str
    tissue_uberon_id: str
    involved_cells: list[CommunityCellRole] = Field(default_factory=list)
    spatial_interaction_summary: str = ""
    spatial_provenance_kind: SpatialProvenanceKind = SpatialProvenanceKind.DECLARED


class HypothesisSpot(BaseModel):
    """Verified strong spot or weak spot annotated onto a target hypothesis."""

    pillar: str
    polarity: SpotPolarity
    strength_or_risk_level: str
    summary: str
    source_ids: list[str] = Field(default_factory=list)
    verbatim_quote: str = ""
    verified: bool = False
    de_risking_experiment: str = ""


class EvidencePillarProfile(BaseModel):
    """Non-filtering evidence layers attached to a synthesised target hypothesis."""

    spatial_community_status: str
    literature_sources_count: int = 0
    full_text_xml_count: int = 0
    de_novo_gene_coverage_ratio: float | None = None
    causal_signalling_summary: str = ""
    orthogonal_corroboration_summary: str = ""
    tractability_summary: str = ""
    clinical_safety_summary: str = ""
    bioinformatics_notes: str = ""


class TargetHypothesisBlueprint(BaseModel):
    """Optional multi-programme or refined target hypothesis synthesis blueprint."""

    title: str
    target_genes: list[str]
    proposed_modality_direction: str
    source_programme_names: list[str]
    mechanistic_summary: str
    preferred_tier: HypothesisTier | None = None
    tier_rationale: str = ""
    primary_niche_name: str = ""
    involved_sender_cells: list[str] = Field(default_factory=list)
    involved_receiver_cells: list[str] = Field(default_factory=list)
    co_involved_cells: list[str] = Field(default_factory=list)
    extra_strong_spots: list[HypothesisSpot] = Field(default_factory=list)
    extra_weak_spots: list[HypothesisSpot] = Field(default_factory=list)
    next_experiments: list[str] = Field(default_factory=list)


class TargetHypothesis(BaseModel):
    """Single prioritised target hypothesis grounded in niche communities and cells."""

    hypothesis_id: str
    tier: HypothesisTier
    rank_in_tier: int = Field(ge=1)
    title: str
    mechanistic_summary: str
    target_genes: list[str]
    proposed_modality_direction: str
    source_programme_names: list[str]
    source_dossier_ids: list[str] = Field(default_factory=list)
    community_contexts: list[NicheCommunityContext] = Field(default_factory=list)
    evidence_pillars: EvidencePillarProfile
    strong_spots: list[HypothesisSpot] = Field(default_factory=list)
    weak_spots: list[HypothesisSpot] = Field(default_factory=list)
    tier_rationale: str = ""
    next_experiments: list[str] = Field(default_factory=list)


class TargetHypothesisPortfolio(BaseModel):
    """Complete non-filtering inventory of tiered target hypotheses (T1H1, T2H1, T3H1)."""

    portfolio_id: str
    dataset_label: str
    generated_utc: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat(timespec="seconds")
    )
    filtering_policy: str = "NO_HARD_FILTERING_EVIDENCE_ANNOTATED_TIERING"
    total_programmes_analysed: int
    total_hypotheses_synthesised: int
    tier_counts: dict[str, int] = Field(default_factory=lambda: {"T1": 0, "T2": 0, "T3": 0})
    community_inventory: list[dict[str, Any]] = Field(default_factory=list)
    hypotheses: list[TargetHypothesis] = Field(default_factory=list)
    compliance_summary: dict[str, Any] = Field(default_factory=dict)
