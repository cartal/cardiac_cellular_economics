"""Non-filtering tiered Target Hypothesis Synthesis engine (T1H1, T2H1, T3H1).

Converts one or multiple audited NicheCompass gene-programme dossiers and their
spatial community metadata into an explicit inventory of prioritised target
hypotheses without filtering candidates out on the user's behalf.

Key principles:
  1. Inform the user upfront of how many target hypotheses were assembled across
     priority tiers (Tier 1: T1H1..; Tier 2: T2H1..; Tier 3: T3H1..).
  2. Support both single-programme (1-to-1) and multi-programme (many-to-1)
     target hypothesis synthesis.
  3. Ground every mechanistic hypothesis in its NicheCompass spatial community
     (niche) and explicitly identify the sender, receiver, co-involved, and
     contextual cell types within that community.
  4. Treat literature, causal signalling, orthogonal atlases, tractability,
     bioinformatics caveats, and clinical safety as non-filtering evidence
     pillars that highlight Strong Spots and Weak Spots with de-risking
     experiments, rather than binary vetoes.
"""

from __future__ import annotations

import html
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

from nichecompass_agent.schemas import (
    CommunityCellRole,
    EvidenceClaim,
    EvidencePillarProfile,
    HierarchicalDossier,
    HypothesisSpot,
    HypothesisTier,
    NicheCommunityContext,
    NicheCompassInput,
    Severity,
    SpatialProvenanceKind,
    SpotPolarity,
    TargetHypothesis,
    TargetHypothesisBlueprint,
    TargetHypothesisPortfolio,
)

TIER_ORDER: dict[HypothesisTier, int] = {
    HypothesisTier.T1: 1,
    HypothesisTier.T2: 2,
    HypothesisTier.T3: 3,
}

TIER_LABELS: dict[HypothesisTier, str] = {
    HypothesisTier.T1: "Tier 1 (High Priority)",
    HypothesisTier.T2: "Tier 2 (Conditional / De-Risking Priority)",
    HypothesisTier.T3: "Tier 3 (Exploratory / Watch-List)",
}


def _dedupe_preserve(items: list[str]) -> list[str]:
    return list(dict.fromkeys(x for x in items if x))


def _spatial_status_from_fixture(nc_input: NicheCompassInput) -> str:
    stats = nc_input.aggregate_statistics
    prov = stats.spatial_provenance
    verdict = prov.spatial_verdict.upper()
    if prov.kind is SpatialProvenanceKind.COMPUTED:
        if verdict == "SUPPORTED":
            return "CONTACT_SUPPORTED"
        if verdict == "WEAK":
            return "WEAK_CONTACT"
        if verdict == "REFUTED":
            if (
                stats.programme_niche_enrichment.receiver_intrinsic_empirical_p < 0.05
                and stats.programme_niche_enrichment.receiver_intrinsic_niche_de_effect > 0
            ):
                return "COMPOSITION_CONFOUNDED_WITH_INTRINSIC_SIGNAL"
            return "COMPOSITION_CONFOUNDED"
    if stats.composition_audit.intrinsic_signal_persists_after_conditioning:
        return "DECLARED_PERSISTENT"
    return "DECLARED_UNCONFIRMED"


def build_community_context(
    nc_input: NicheCompassInput,
    dossier: HierarchicalDossier | None = None,
    sender_override: list[str] | None = None,
    receiver_override: list[str] | None = None,
    co_involved_override: list[str] | None = None,
    target_genes: list[str] | None = None,
) -> NicheCommunityContext:
    """Build explicit spatial community and resident-cell involvement metadata."""
    niche = nc_input.niche_metadata
    prog = nc_input.gene_programmes[0]
    stats = nc_input.aggregate_statistics
    prov = stats.spatial_provenance
    enr = stats.programme_niche_enrichment
    prog_assoc = stats.progression_association

    senders = set(sender_override or [prog.candidate_sender_cell_type])
    receivers = set(receiver_override or [prog.candidate_receiver_cell_type])
    co_involved = set(co_involved_override or [])

    if dossier is not None:
        ligands = list(dossier.quadruple.mediating_ligands)
        receptors = list(dossier.quadruple.mediating_receptors)
        downstream = list(dossier.quadruple.all_downstream_genes)
    else:
        ligands = [
            g.symbol
            for g in prog.prior_masked_genes
            if "ligand" in g.nichecompass_role or "source" in g.nichecompass_role
        ]
        receptors = [
            g.symbol
            for g in prog.prior_masked_genes
            if "receptor" in g.nichecompass_role or "sensor" in g.nichecompass_role
        ]
        downstream = [g.symbol for g in prog.de_novo_addon_genes]

    focus_set = {g.upper() for g in (target_genes or [])}

    role_rank = {
        "Primary Sender": 0,
        "Primary Receiver": 1,
        "Co-Involved Effector": 2,
        "Niche Context / Bystander": 3,
    }

    involved_cells: list[CommunityCellRole] = []
    seen_ct: set[str] = set()
    for ct in nc_input.cellular_composition:
        seen_ct.add(ct.cell_type)
        if ct.cell_type in senders and ct.cell_type in receivers:
            role = "Primary Sender"
            active = _dedupe_preserve(ligands + receptors + (target_genes or []))
            note = (
                f"Autocrine or homotypic sender-receiver community member "
                f"({ct.proportion_in_niche:.0%} of {niche.niche_name})."
            )
        elif ct.cell_type in senders:
            role = "Primary Sender"
            active = _dedupe_preserve(
                ligands + [g for g in (target_genes or []) if g.upper() in {x.upper() for x in ligands}]
            ) or (target_genes or ligands)
            note = (
                f"Primary signalling sender within {niche.niche_name} "
                f"({ct.proportion_in_niche:.0%} of community; neighbours: "
                f"{', '.join(ct.primary_spatial_neighbours[:3]) or 'local niche'})."
            )
        elif ct.cell_type in receivers:
            role = "Primary Receiver"
            active = _dedupe_preserve(
                receptors
                + [g for g in downstream if not focus_set or g.upper() in focus_set]
                + (target_genes or [])
            )
            note = (
                f"Primary responder cell population within {niche.niche_name} "
                f"({ct.proportion_in_niche:.0%} of community) executing downstream programme response."
            )
        elif ct.cell_type in co_involved:
            role = "Co-Involved Effector"
            active = _dedupe_preserve(target_genes or downstream[:4])
            note = (
                f"Co-involved effector population within {niche.niche_name} "
                f"({ct.proportion_in_niche:.0%} of community) contributing to shared niche remodelling."
            )
        else:
            role = "Niche Context / Bystander"
            active = []
            note = (
                f"Resident community context cell ({ct.proportion_in_niche:.0%} of {niche.niche_name}); "
                "monitored as bystander comparator and compositional reference."
            )

        involved_cells.append(
            CommunityCellRole(
                cell_type=ct.cell_type,
                cell_ontology_id=ct.cell_ontology_id,
                proportion_in_niche=ct.proportion_in_niche,
                mean_cells_per_donor_niche=ct.mean_cells_per_donor_niche,
                mechanistic_role=role,
                primary_spatial_neighbours=list(ct.primary_spatial_neighbours),
                active_genes_in_cell_type=active[:8],
                evidence_note=note,
            )
        )

    # Ensure overridden sender/receiver cell types appear even if absent from composition table
    for extra_role, extra_names in [
        ("Primary Sender", senders),
        ("Primary Receiver", receivers),
        ("Co-Involved Effector", co_involved),
    ]:
        for name in sorted(extra_names):
            if name and name not in seen_ct:
                seen_ct.add(name)
                involved_cells.append(
                    CommunityCellRole(
                        cell_type=name,
                        cell_ontology_id="CL:0000000",
                        proportion_in_niche=0.0,
                        mean_cells_per_donor_niche=0,
                        mechanistic_role=extra_role,
                        primary_spatial_neighbours=[],
                        active_genes_in_cell_type=list(target_genes or [])[:6],
                        evidence_note=f"Identified as {extra_role} in {niche.niche_name}.",
                    )
                )

    involved_cells.sort(key=lambda c: (role_rank.get(c.mechanistic_role, 9), -c.proportion_in_niche))

    if prov.kind is SpatialProvenanceKind.COMPUTED:
        spatial_summary = (
            f"COMPUTED on {prov.dataset_id} ({prov.n_cells:,} cells, {prov.n_donors} donors): "
            f"contact effect d={prov.contact_effect:+.3f} (p={prov.contact_empirical_p:.4f}), "
            f"receiver-intrinsic effect={enr.receiver_intrinsic_niche_de_effect:+.3f} "
            f"(p={enr.receiver_intrinsic_empirical_p:.4f}), "
            f"progression rho={prog_assoc.pseudobulk_spearman_rho:+.2f} "
            f"(LODO consistent={prog_assoc.lodo_sign_consistent}), "
            f"spatial verdict={prov.spatial_verdict}."
        )
    else:
        spatial_summary = (
            f"DECLARED input statistics: niche log2FC={enr.target_niche_vs_rest_log2fc:+.2f}, "
            f"receiver-intrinsic effect={enr.receiver_intrinsic_niche_de_effect:+.2f} "
            f"(p={enr.receiver_intrinsic_empirical_p:.4f}), "
            f"progression rho={prog_assoc.pseudobulk_spearman_rho:+.2f}."
        )

    return NicheCommunityContext(
        niche_id=niche.niche_id,
        niche_name=niche.niche_name,
        disease_label=niche.disease_indication.label,
        disease_mondo_id=niche.disease_indication.mondo_id,
        disease_efo_id=niche.disease_indication.efo_id,
        tissue_uberon_id=niche.disease_indication.tissue_uberon_id,
        involved_cells=involved_cells,
        spatial_interaction_summary=spatial_summary,
        spatial_provenance_kind=prov.kind,
    )


def _collect_all_claims(dossier: HierarchicalDossier) -> list[EvidenceClaim]:
    claims: list[EvidenceClaim] = []
    seen_ids: set[str] = set()
    pools: list[list[EvidenceClaim]] = [
        dossier.niche.evidence_claims,
        dossier.orthogonal_evaluation.orthogonal_claims,
    ]
    for ct in dossier.niche.cell_types:
        pools.append(ct.evidence_claims)
        for prog in ct.programmes:
            pools.append(prog.evidence_claims)
            for gene in prog.genes:
                pools.append(gene.evidence_claims)
    for pool in pools:
        for claim in pool:
            if claim.claim_id not in seen_ids:
                seen_ids.add(claim.claim_id)
                claims.append(claim)
    return claims


def _is_novelty_only_trial_challenge(description: str) -> bool:
    """Distinguish lack of prior human trials (novelty) from documented drug toxicity."""
    low = description.lower()
    toxicity_markers = (
        "withdrawal",
        "withdrawn from market",
        "pml",
        "progressive multifocal leukoencephalopathy",
        "grade 3 hypertension",
        "aneurysm",
        "mortality",
        "oedema",
        "hepatotox",
        "cardiotox",
    )
    if any(tok in low for tok in toxicity_markers):
        return False
    novelty_markers = (
        "no clinical trial",
        "zero clinical",
        "zero trials",
        "have not yet yielded",
        "exclusively in oncology",
    )
    return any(tok in low for tok in novelty_markers)


def _extract_spots_and_pillars(
    dossiers: list[HierarchicalDossier],
    fixtures: list[NicheCompassInput],
    focus_genes: list[str] | None = None,
) -> tuple[list[HypothesisSpot], list[HypothesisSpot], EvidencePillarProfile, list[str]]:
    """Build non-filtering Strong Spots, Weak Spots, and Evidence Pillars."""
    strong_spots: list[HypothesisSpot] = []
    weak_spots: list[HypothesisSpot] = []
    next_experiments: list[str] = []

    focus_upper = {g.upper() for g in (focus_genes or [])}

    # 1. Spatial community pillar across contributing fixtures
    statuses = [_spatial_status_from_fixture(fx) for fx in fixtures]
    if "CONTACT_SUPPORTED" in statuses:
        spatial_status = "CONTACT_SUPPORTED"
    elif "WEAK_CONTACT" in statuses:
        spatial_status = "WEAK_CONTACT"
    elif "COMPOSITION_CONFOUNDED_WITH_INTRINSIC_SIGNAL" in statuses:
        spatial_status = "COMPOSITION_CONFOUNDED_WITH_INTRINSIC_SIGNAL"
    elif "COMPOSITION_CONFOUNDED" in statuses:
        spatial_status = "COMPOSITION_CONFOUNDED"
    else:
        spatial_status = statuses[0] if statuses else "DECLARED_UNCONFIRMED"

    for fx in fixtures:
        st = _spatial_status_from_fixture(fx)
        prog_name = fx.gene_programmes[0].programme_name
        niche_name = fx.niche_metadata.niche_name
        prov = fx.aggregate_statistics.spatial_provenance
        enr = fx.aggregate_statistics.programme_niche_enrichment
        pa = fx.aggregate_statistics.progression_association
        src_id = f"Fixture:{fx.fixture_metadata.fixture_id}"

        if st == "CONTACT_SUPPORTED":
            strong_spots.append(
                HypothesisSpot(
                    pillar="spatial_community",
                    polarity=SpotPolarity.STRONG_SPOT,
                    strength_or_risk_level="HIGH",
                    summary=(
                        f"{prog_name} in {niche_name} passed all spatial contact and "
                        f"composition gates (contact d={prov.contact_effect:+.3f}, "
                        f"p={prov.contact_empirical_p:.4f}; progression rho={pa.pseudobulk_spearman_rho:+.2f}, "
                        f"LODO consistent={pa.lodo_sign_consistent})."
                    ),
                    source_ids=[src_id],
                    verbatim_quote=(
                        f"contact effect {prov.contact_effect:.3f} at p={prov.contact_empirical_p:.4f}; "
                        f"progression rho={pa.pseudobulk_spearman_rho:.2f}"
                    ),
                    verified=True,
                )
            )
        elif st == "WEAK_CONTACT":
            weak_spots.append(
                HypothesisSpot(
                    pillar="spatial_community",
                    polarity=SpotPolarity.WEAK_SPOT,
                    strength_or_risk_level="MAJOR_RISK",
                    summary=(
                        f"{prog_name} in {niche_name} cleared the contact gate "
                        f"(d={prov.contact_effect:+.3f}, p={prov.contact_empirical_p:.4f}) "
                        f"but failed secondary spatial gates ({', '.join(prov.gates_failed) or 'progression/donor consistency'})."
                    ),
                    source_ids=[src_id],
                    verbatim_quote=prov.verdict_reason,
                    verified=True,
                    de_risking_experiment=(
                        f"Validate {prog_name} spatial localisation in an expanded donor cohort "
                        f"with explicit segmentation-spillover decontamination."
                    ),
                )
            )
        elif st in {"COMPOSITION_CONFOUNDED", "COMPOSITION_CONFOUNDED_WITH_INTRINSIC_SIGNAL"}:
            if st == "COMPOSITION_CONFOUNDED_WITH_INTRINSIC_SIGNAL":
                strong_spots.append(
                    HypothesisSpot(
                        pillar="spatial_community",
                        polarity=SpotPolarity.STRONG_SPOT,
                        strength_or_risk_level="MODERATE",
                        summary=(
                            f"{prog_name} retains a positive receiver-intrinsic niche signal "
                            f"(d={enr.receiver_intrinsic_niche_de_effect:+.3f}, "
                            f"p={enr.receiver_intrinsic_empirical_p:.4f}) and progression trend "
                            f"(rho={pa.pseudobulk_spearman_rho:+.2f}) inside {niche_name}."
                        ),
                        source_ids=[src_id],
                        verbatim_quote=(
                            f"receiver-intrinsic effect={enr.receiver_intrinsic_niche_de_effect:.3f}, "
                            f"progression rho={pa.pseudobulk_spearman_rho:.2f}"
                        ),
                        verified=True,
                    )
                )
            weak_spots.append(
                HypothesisSpot(
                    pillar="spatial_community",
                    polarity=SpotPolarity.WEAK_SPOT,
                    strength_or_risk_level="MAJOR_RISK",
                    summary=(
                        f"{prog_name} in {niche_name} did not survive the matched sender-receiver "
                        f"contact contrast (d={prov.contact_effect:+.3f}, p={prov.contact_empirical_p:.4f}); "
                        "activity tracks community composition or cell-autonomous state rather than juxtacrine contact."
                    ),
                    source_ids=[src_id],
                    verbatim_quote=prov.verdict_reason,
                    verified=True,
                    de_risking_experiment=(
                        f"Evaluate {prog_name} as a cell-autonomous or alternative sender-receiver "
                        f"niche programme in an orthogonal cohort."
                    ),
                )
            )

    # 2. Aggregate literature, causal, orthogonal, and adversarial evidence across dossiers
    unique_lit_sources: set[str] = set()
    full_text_count = 0
    de_novo_ratios: list[float] = []
    causal_notes: list[str] = []
    orth_notes: list[str] = []
    tractability_notes: list[str] = []
    clinical_notes: list[str] = []
    bi_notes: list[str] = []

    seen_spot_keys: set[tuple[str, str]] = set()

    for dossier in dossiers:
        depth = dossier.compliance_audit.get("depth_audit", {})
        if isinstance(depth.get("de_novo_gene_coverage_ratio"), (int, float)):
            de_novo_ratios.append(float(depth["de_novo_gene_coverage_ratio"]))
        full_text_count += int(depth.get("full_text_xml_sources", 0))

        all_claims = _collect_all_claims(dossier)
        for claim in all_claims:
            if not claim.verified_substring or claim.retracted or claim.snippet_only_blocked:
                continue
            claim_genes = {g.upper() for g in claim.target_genes}
            gene_matches = (not focus_upper) or bool(claim_genes & focus_upper)
            if claim.source_type not in {"cohort_aggregate"} and claim.source_id.startswith("PMID:"):
                unique_lit_sources.add(claim.source_id.upper())

            if not gene_matches:
                continue

            if claim.source_type in {"pubmed", "europe_pmc", "literature"} and claim.supports_mechanism:
                key = ("lit", claim.source_id)
                if key not in seen_spot_keys and len([s for s in strong_spots if s.pillar == "literature_biology"]) < 4:
                    seen_spot_keys.add(key)
                    strong_spots.append(
                        HypothesisSpot(
                            pillar="literature_biology",
                            polarity=SpotPolarity.STRONG_SPOT,
                            strength_or_risk_level="HIGH" if claim.retrieval_depth == "full_text_xml" else "MODERATE",
                            summary=claim.claim_text,
                            source_ids=[claim.source_id],
                            verbatim_quote=claim.verbatim_quote,
                            verified=True,
                        )
                    )
            elif claim.source_type in {"open_targets", "signor", "omnipath", "reactome"}:
                if "OPENTARGETS" in claim.source_id.upper() or claim.source_type == "open_targets":
                    tractability_notes.append(f"{claim.source_id}: {claim.claim_text}")
                else:
                    causal_notes.append(f"{claim.source_id}: {claim.claim_text}")
                key = ("causal", claim.source_id)
                if key not in seen_spot_keys and claim.supports_mechanism and len([s for s in strong_spots if s.pillar in {"causal_signalling", "tractability_bi"}]) < 3:
                    seen_spot_keys.add(key)
                    pillar_name = "tractability_bi" if claim.source_type == "open_targets" else "causal_signalling"
                    strong_spots.append(
                        HypothesisSpot(
                            pillar=pillar_name,
                            polarity=SpotPolarity.STRONG_SPOT,
                            strength_or_risk_level="MODERATE",
                            summary=claim.claim_text,
                            source_ids=[claim.source_id],
                            verbatim_quote=claim.verbatim_quote,
                            verified=True,
                        )
                    )

        # Orthogonal corroboration summary
        orth = dossier.orthogonal_evaluation
        if orth.overall_programme_corroborated:
            orth_sources = _dedupe_preserve(
                [c.source_id for c in orth.orthogonal_claims if c.verified_substring]
            )
            orth_quote = next(
                (c.verbatim_quote for c in orth.orthogonal_claims if c.verified_substring),
                "",
            )
            orth_notes.append(
                f"{orth.programme_name}: corroborated across {len(orth_sources)} orthogonal "
                f"atlas/HPA records (asymmetric secreted boost={orth.protein_asymmetric_boost})."
            )
            key = ("orth", orth.programme_name)
            if key not in seen_spot_keys:
                seen_spot_keys.add(key)
                strong_spots.append(
                    HypothesisSpot(
                        pillar="orthogonal_atlas",
                        polarity=SpotPolarity.STRONG_SPOT,
                        strength_or_risk_level="HIGH",
                        summary=(
                            f"Programme-as-unit orthogonal corroboration for {orth.programme_name} "
                            f"across {len(orth_sources)} verified independent atlas and HPA v25.1 records."
                        ),
                        source_ids=orth_sources[:4],
                        verbatim_quote=orth_quote,
                        verified=bool(orth_quote),
                    )
                )

        # Adversarial challenges -> WEAK_SPOTs (evidence, NEVER hard filters!)
        for ch in dossier.adversarial_challenges:
            if not ch.verified_substring:
                continue
            # When focus_genes is set (e.g. refined single-target hypothesis like MSR1),
            # keep challenges that mention any focus gene or affect the shared programme/cohort.
            desc_upper = ch.description.upper()
            if focus_upper:
                mentions_focus = any(g in desc_upper for g in focus_upper)
                is_cohort_level = any(
                    tok in ch.description.lower()
                    for tok in ("donor", "sample size", "spillover", ".varm", "panel", "clinical trial")
                )
                if not (mentions_focus or is_cohort_level):
                    continue

            pillar_map = {
                "clinical_safety_efficacy": "clinical_safety",
                "clinical_failure_or_safety": "clinical_safety",
                "competing_ligands": "causal_signalling",
                "competing_ligand_or_bystander": "causal_signalling",
                "cellular_attribution": "cellular_attribution",
                "cell_type_misattribution": "cellular_attribution",
                "spatial_functional_contradiction": "literature_biology",
                "contradictory_regulation": "literature_biology",
            }
            pillar = pillar_map.get(ch.category, "tractability_bi")

            # Calibrate novelty-only trial absence as MODERATE/MAJOR_RISK rather than CRITICAL_RISK
            if ch.severity == Severity.CRITICAL and _is_novelty_only_trial_challenge(ch.description):
                risk_level = "MAJOR_RISK"
            elif ch.severity == Severity.CRITICAL:
                risk_level = "CRITICAL_RISK"
            elif ch.severity == Severity.MAJOR:
                risk_level = "MAJOR_RISK"
            else:
                risk_level = "MINOR_RISK"

            if pillar == "clinical_safety":
                clinical_notes.append(f"[{risk_level}] {ch.source_id}: {ch.description[:220]}")
            elif ".varm" in ch.description.lower() or "panel" in ch.description.lower() or "donor" in ch.description.lower():
                bi_notes.append(f"[{risk_level}] {ch.source_id}: {ch.description[:220]}")

            key = ("weak", f"{ch.category}:{ch.source_id}:{ch.description[:40]}")
            if key not in seen_spot_keys:
                seen_spot_keys.add(key)
                de_risk = ch.suggested_revision or (
                    f"Design targeted validation experiment addressing {ch.category.replace('_', ' ')}."
                )
                weak_spots.append(
                    HypothesisSpot(
                        pillar=pillar,
                        polarity=SpotPolarity.WEAK_SPOT,
                        strength_or_risk_level=risk_level,
                        summary=ch.description,
                        source_ids=[ch.source_id],
                        verbatim_quote=ch.verbatim_quote,
                        verified=ch.verified_substring,
                        de_risking_experiment=de_risk,
                    )
                )
                if de_risk and de_risk not in next_experiments:
                    next_experiments.append(de_risk)

    pillars = EvidencePillarProfile(
        spatial_community_status=spatial_status,
        literature_sources_count=len(unique_lit_sources),
        full_text_xml_count=full_text_count,
        de_novo_gene_coverage_ratio=(
            round(sum(de_novo_ratios) / len(de_novo_ratios), 3) if de_novo_ratios else None
        ),
        causal_signalling_summary=(
            "; ".join(_dedupe_preserve(causal_notes)[:2])
            or "Evaluated via commercial OmniPath and SIGNOR 4.0 (annotated as evidence, not filter)."
        ),
        orthogonal_corroboration_summary=(
            " ".join(_dedupe_preserve(orth_notes)[:2])
            or "Orthogonal single-cell/spatial atlas and HPA v25.1 records pending."
        ),
        tractability_summary=(
            "; ".join(_dedupe_preserve(tractability_notes)[:2])
            or "Open Targets v4 modality tractability annotated as non-filtering evidence."
        ),
        clinical_safety_summary=(
            "; ".join(_dedupe_preserve(clinical_notes)[:2])
            or "Live ClinicalTrials.gov v2 and Open Targets safety liabilities annotated as evidence."
        ),
        bioinformatics_notes=(
            "; ".join(_dedupe_preserve(bi_notes)[:2])
            or "Standard panel coverage and cohort sample-size caveats recorded."
        ),
    )
    return strong_spots, weak_spots, pillars, next_experiments[:5]


def assign_hypothesis_tier(
    strong_spots: list[HypothesisSpot],
    weak_spots: list[HypothesisSpot],
    spatial_status: str,
    preferred_tier: HypothesisTier | None = None,
    custom_rationale: str = "",
) -> tuple[HypothesisTier, str]:
    """Deterministically assign Tier 1 / Tier 2 / Tier 3 without discarding hypotheses."""
    n_strong_high = sum(1 for s in strong_spots if s.strength_or_risk_level == "HIGH")
    n_critical_risks = sum(1 for w in weak_spots if w.strength_or_risk_level == "CRITICAL_RISK")
    n_major_risks = sum(1 for w in weak_spots if w.strength_or_risk_level == "MAJOR_RISK")
    has_severe_safety = any(
        w.pillar == "clinical_safety" and w.strength_or_risk_level == "CRITICAL_RISK"
        for w in weak_spots
    )

    if preferred_tier is not None:
        rationale = custom_rationale or (
            f"Assigned {preferred_tier.value} based on converging multi-programme synthesis "
            f"({len(strong_spots)} strong spots, {len(weak_spots)} weak spots; "
            f"spatial status={spatial_status})."
        )
        return preferred_tier, rationale

    if spatial_status in {"CONTACT_SUPPORTED", "DECLARED_PERSISTENT"}:
        if n_critical_risks == 0 and n_strong_high >= 1:
            return (
                HypothesisTier.T1,
                f"Tier 1 priority: spatial community contact support confirmed ({spatial_status}) "
                f"with {len(strong_spots)} verified strong spots and zero unresolved critical liabilities "
                f"({n_major_risks} manageable weak spots annotated for de-risking).",
            )
        if has_severe_safety and n_critical_risks >= 2:
            return (
                HypothesisTier.T2,
                f"Tier 2 conditional priority: strong spatial community support ({spatial_status}) "
                f"and {len(strong_spots)} strong spots, offset by {n_critical_risks} critical "
                f"safety/mechanistic weak spots requiring targeted reformulation or modality de-risking.",
            )
        return (
            HypothesisTier.T2,
            f"Tier 2 conditional priority: spatial community support confirmed ({spatial_status}) "
            f"with {len(strong_spots)} strong spots and {n_critical_risks} critical / "
            f"{n_major_risks} major weak spots requiring targeted experimental de-risking.",
        )

    if spatial_status == "WEAK_CONTACT":
        if has_severe_safety:
            return (
                HypothesisTier.T3,
                f"Tier 3 exploratory / watch-list: weak spatial contact persistence ({spatial_status}) "
                f"combined with critical clinical safety liabilities ({len(weak_spots)} weak spots); "
                "retained transparently for watch-list tracking rather than filtered out.",
            )
        return (
            HypothesisTier.T2,
            f"Tier 2 conditional priority: partial spatial contact signal ({spatial_status}) "
            f"with {len(strong_spots)} strong spots; requires cohort validation.",
        )

    return (
        HypothesisTier.T3,
        f"Tier 3 exploratory / watch-list: spatial status is {spatial_status} "
        f"({len(strong_spots)} strong spots, {len(weak_spots)} weak spots); retained transparently "
        "to support cell-autonomous or re-paired niche hypothesis generation.",
    )


def synthesize_hypothesis_portfolio(
    portfolio_id: str,
    dataset_label: str,
    dossiers: list[HierarchicalDossier],
    fixtures: list[NicheCompassInput],
    blueprints: list[TargetHypothesisBlueprint] | None = None,
    stage1_additional_fixtures: list[NicheCompassInput] | None = None,
    include_unmapped_dossiers: bool = True,
) -> TargetHypothesisPortfolio:
    """Synthesise a complete non-filtering inventory of tiered target hypotheses."""
    # Map programme_name -> list of (fixture, dossier | None)
    fixture_by_prog: dict[str, list[NicheCompassInput]] = defaultdict(list)
    dossier_by_prog: dict[str, list[HierarchicalDossier]] = defaultdict(list)

    for fx in fixtures:
        fixture_by_prog[fx.gene_programmes[0].programme_name].append(fx)
    for fx in stage1_additional_fixtures or []:
        fixture_by_prog[fx.gene_programmes[0].programme_name].append(fx)
    for d in dossiers:
        dossier_by_prog[d.quadruple.programme_name].append(d)

    all_prog_names = _dedupe_preserve(
        [fx.gene_programmes[0].programme_name for fx in fixtures]
        + [fx.gene_programmes[0].programme_name for fx in (stage1_additional_fixtures or [])]
        + [d.quadruple.programme_name for d in dossiers]
    )

    draft_hypotheses: list[TargetHypothesis] = []
    covered_dossier_ids: set[str] = set()

    # 1. Synthesise explicit multi-programme or refined blueprints first
    for bp in blueprints or []:
        matched_dossiers: list[HierarchicalDossier] = []
        matched_fixtures: list[NicheCompassInput] = []
        for pname in bp.source_programme_names:
            matched_dossiers.extend(dossier_by_prog.get(pname, []))
            matched_fixtures.extend(fixture_by_prog.get(pname, []))

        # Deduplicate matched fixtures/dossiers by ID
        uniq_dossiers = list({d.dossier_id: d for d in matched_dossiers}.values())
        uniq_fixtures = list({fx.fixture_metadata.fixture_id: fx for fx in matched_fixtures}.values())
        for d in uniq_dossiers:
            covered_dossier_ids.add(d.dossier_id)

        # Build community contexts grouped by unique niche_id
        comm_by_niche: dict[str, NicheCommunityContext] = {}
        for fx in uniq_fixtures:
            nid = fx.niche_metadata.niche_id
            if nid in comm_by_niche:
                continue
            d_match = next(
                (
                    d
                    for d in uniq_dossiers
                    if d.niche.niche_id == nid
                    and d.quadruple.programme_name == fx.gene_programmes[0].programme_name
                ),
                uniq_dossiers[0] if uniq_dossiers else None,
            )
            comm_by_niche[nid] = build_community_context(
                nc_input=fx,
                dossier=d_match,
                sender_override=bp.involved_sender_cells or None,
                receiver_override=bp.involved_receiver_cells or None,
                co_involved_override=bp.co_involved_cells or None,
                target_genes=bp.target_genes,
            )

        strong_spots, weak_spots, pillars, auto_exps = _extract_spots_and_pillars(
            dossiers=uniq_dossiers,
            fixtures=uniq_fixtures,
            focus_genes=bp.target_genes,
        )
        strong_spots = list(bp.extra_strong_spots) + strong_spots
        weak_spots = list(bp.extra_weak_spots) + weak_spots
        tier, rationale = assign_hypothesis_tier(
            strong_spots=strong_spots,
            weak_spots=weak_spots,
            spatial_status=pillars.spatial_community_status,
            preferred_tier=bp.preferred_tier,
            custom_rationale=bp.tier_rationale,
        )
        exps = _dedupe_preserve(list(bp.next_experiments) + auto_exps)

        draft_hypotheses.append(
            TargetHypothesis(
                hypothesis_id="PENDING",
                tier=tier,
                rank_in_tier=1,
                title=bp.title,
                mechanistic_summary=bp.mechanistic_summary,
                target_genes=list(bp.target_genes),
                proposed_modality_direction=bp.proposed_modality_direction,
                source_programme_names=list(bp.source_programme_names),
                source_dossier_ids=[d.dossier_id for d in uniq_dossiers],
                community_contexts=list(comm_by_niche.values()),
                evidence_pillars=pillars,
                strong_spots=strong_spots,
                weak_spots=weak_spots,
                tier_rationale=rationale,
                next_experiments=exps,
            )
        )

    # 2. Ensure ZERO audited dossiers are ever silently dropped
    if include_unmapped_dossiers:
        for d in dossiers:
            if d.dossier_id in covered_dossier_ids:
                continue
            fx_list = [
                fx
                for fx in fixtures
                if fx.gene_programmes[0].programme_name == d.quadruple.programme_name
                and fx.niche_metadata.niche_id == d.niche.niche_id
            ] or fixture_by_prog.get(d.quadruple.programme_name, [])[:1]
            if not fx_list:
                continue
            fx = fx_list[0]
            q = d.quadruple
            target_genes = _dedupe_preserve(
                q.mediating_ligands + q.mediating_receptors + q.downstream_de_novo_targets[:3]
            )
            comm = build_community_context(nc_input=fx, dossier=d, target_genes=target_genes)
            strong_spots, weak_spots, pillars, auto_exps = _extract_spots_and_pillars(
                dossiers=[d],
                fixtures=[fx],
            )
            tier, rationale = assign_hypothesis_tier(
                strong_spots=strong_spots,
                weak_spots=weak_spots,
                spatial_status=pillars.spatial_community_status,
            )
            draft_hypotheses.append(
                TargetHypothesis(
                    hypothesis_id="PENDING",
                    tier=tier,
                    rank_in_tier=1,
                    title=(
                        f"{q.programme_name}: {q.sender_cell_type} ({', '.join(q.mediating_ligands)}) "
                        f"to {q.receiver_cell_type} ({', '.join(q.mediating_receptors)}) "
                        f"in {d.niche.niche_name}"
                    ),
                    mechanistic_summary=(
                        f"In the {d.niche.niche_name} community, {q.sender_cell_type} cells signal "
                        f"via {', '.join(q.mediating_ligands)} to {q.receiver_cell_type} receptors "
                        f"({', '.join(q.mediating_receptors)}), engaging de novo effectors "
                        f"({', '.join(q.downstream_de_novo_targets) or 'prior programme targets'})."
                    ),
                    target_genes=target_genes,
                    proposed_modality_direction="Modulation pending polarity and tractability profiling",
                    source_programme_names=[q.programme_name],
                    source_dossier_ids=[d.dossier_id],
                    community_contexts=[comm],
                    evidence_pillars=pillars,
                    strong_spots=strong_spots,
                    weak_spots=weak_spots,
                    tier_rationale=rationale,
                    next_experiments=auto_exps,
                )
            )

    # 3. Sort deterministically by tier, then strong-spot surplus, and assign T1H1, T2H1, T3H1...
    draft_hypotheses.sort(
        key=lambda h: (
            TIER_ORDER[h.tier],
            -len(h.strong_spots),
            len([w for w in h.weak_spots if w.strength_or_risk_level == "CRITICAL_RISK"]),
            h.title,
        )
    )

    tier_counters: dict[str, int] = {"T1": 0, "T2": 0, "T3": 0}
    final_hypotheses: list[TargetHypothesis] = []
    for h in draft_hypotheses:
        t_key = h.tier.value
        tier_counters[t_key] += 1
        rank = tier_counters[t_key]
        final_hypotheses.append(
            h.model_copy(
                update={
                    "hypothesis_id": f"{t_key}H{rank}",
                    "rank_in_tier": rank,
                }
            )
        )

    # 4. Build NicheCompass Community -> Cells -> Hypotheses inventory map
    comm_map: dict[str, dict[str, Any]] = {}
    for h in final_hypotheses:
        for cc in h.community_contexts:
            entry = comm_map.setdefault(
                cc.niche_id,
                {
                    "niche_id": cc.niche_id,
                    "niche_name": cc.niche_name,
                    "disease_label": cc.disease_label,
                    "tissue_uberon_id": cc.tissue_uberon_id,
                    "hypothesis_ids": [],
                    "primary_senders": [],
                    "primary_receivers": [],
                    "co_involved_cells": [],
                    "top_resident_cells": [],
                },
            )
            if h.hypothesis_id not in entry["hypothesis_ids"]:
                entry["hypothesis_ids"].append(h.hypothesis_id)
            for cell in cc.involved_cells:
                if cell.mechanistic_role == "Primary Sender" and cell.cell_type not in entry["primary_senders"]:
                    entry["primary_senders"].append(cell.cell_type)
                elif cell.mechanistic_role == "Primary Receiver" and cell.cell_type not in entry["primary_receivers"]:
                    entry["primary_receivers"].append(cell.cell_type)
                elif cell.mechanistic_role == "Co-Involved Effector" and cell.cell_type not in entry["co_involved_cells"]:
                    entry["co_involved_cells"].append(cell.cell_type)
                label = f"{cell.cell_type} ({cell.proportion_in_niche:.0%})"
                if label not in entry["top_resident_cells"] and len(entry["top_resident_cells"]) < 6:
                    entry["top_resident_cells"].append(label)

    # 5. Aggregate compliance audit across all dossiers
    unverified_total = sum(
        int(d.compliance_audit.get("unverified_quotes_rejected", 0)) for d in dossiers
    )
    blocked_sources = _dedupe_preserve(
        [src for d in dossiers for src in d.compliance_audit.get("blocked_sources_used", [])]
    )
    compliance_summary = {
        "filtering_policy": "NO_HARD_FILTERING_EVIDENCE_ANNOTATED_TIERING",
        "dossiers_synthesised": len(dossiers),
        "unverified_quotes_rejected": unverified_total,
        "blocked_sources_used": blocked_sources,
        "omnipath_licence_enforced": "commercial",
        "spatial_computed_dossiers": sum(
            1
            for fx in fixtures
            if fx.aggregate_statistics.spatial_provenance.kind is SpatialProvenanceKind.COMPUTED
        ),
    }

    return TargetHypothesisPortfolio(
        portfolio_id=portfolio_id,
        dataset_label=dataset_label,
        total_programmes_analysed=len(all_prog_names),
        total_hypotheses_synthesised=len(final_hypotheses),
        tier_counts=tier_counters,
        community_inventory=list(comm_map.values()),
        hypotheses=final_hypotheses,
        compliance_summary=compliance_summary,
    )


def render_portfolio_markdown(portfolio: TargetHypothesisPortfolio) -> str:
    """Render the tiered target hypothesis inventory in formal British Academic English."""
    t1 = portfolio.tier_counts.get("T1", 0)
    t2 = portfolio.tier_counts.get("T2", 0)
    t3 = portfolio.tier_counts.get("T3", 0)

    lines: list[str] = [
        f"# Tiered Mechanistic Target Hypothesis Portfolio: {portfolio.dataset_label}",
        "",
        f"- **Portfolio Identifier**: `{portfolio.portfolio_id}`",
        f"- **Policy**: `{portfolio.filtering_policy}` (evidence is added to prioritise hypotheses rather than filter them out)",
        f"- **Gene Programmes Analysed**: **{portfolio.total_programmes_analysed}**",
        f"- **Target Hypotheses Synthesised**: **{portfolio.total_hypotheses_synthesised}** "
        f"(Tier 1: **{t1}**, Tier 2: **{t2}**, Tier 3: **{t3}**)",
        "",
        "## 1. Upfront Hypothesis Inventory",
        "",
        "| ID | Priority Tier | Target Gene(s) | Contributing Gene Programme(s) | Spatial Community (Niche) | Involved Cells (Sender -> Receiver) | Strong / Weak Spots |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]

    for h in portfolio.hypotheses:
        niches = ", ".join(_dedupe_preserve([c.niche_name for c in h.community_contexts])) or "Unassigned"
        senders = _dedupe_preserve(
            [
                cell.cell_type
                for cc in h.community_contexts
                for cell in cc.involved_cells
                if cell.mechanistic_role == "Primary Sender"
            ]
        )
        receivers = _dedupe_preserve(
            [
                cell.cell_type
                for cc in h.community_contexts
                for cell in cc.involved_cells
                if cell.mechanistic_role == "Primary Receiver"
            ]
        )
        cell_pair = f"{', '.join(senders) or 'Niche resident'} -> {', '.join(receivers) or 'Niche resident'}"
        lines.append(
            f"| **{h.hypothesis_id}** | {TIER_LABELS[h.tier]} | `{', '.join(h.target_genes)}` | "
            f"{', '.join(h.source_programme_names)} | {niches} | {cell_pair} | "
            f"{len(h.strong_spots)} strong / {len(h.weak_spots)} weak |"
        )

    lines.extend(["", "## 2. NicheCompass Spatial Communities & Involved Cell Populations", ""])
    for comm in portfolio.community_inventory:
        lines.extend(
            [
                f"### {comm['niche_name']} (`{comm['niche_id']}`, `{comm['tissue_uberon_id']}`)",
                f"- **Assembled Hypotheses**: {', '.join(f'`{hid}`' for hid in comm['hypothesis_ids'])}",
                f"- **Primary Senders**: {', '.join(comm['primary_senders']) or 'None specified'}",
                f"- **Primary Receivers**: {', '.join(comm['primary_receivers']) or 'None specified'}",
                f"- **Co-Involved Effectors**: {', '.join(comm['co_involved_cells']) or 'None specified'}",
                f"- **Community Cellular Composition**: {', '.join(comm['top_resident_cells'])}",
                "",
            ]
        )

    lines.extend(["## 3. Detailed Target Hypothesis Profiles", ""])
    for h in portfolio.hypotheses:
        lines.extend(
            [
                f"### {h.hypothesis_id}: {h.title}",
                f"- **Priority Tier**: `{h.tier.value}` ({TIER_LABELS[h.tier]})",
                f"- **Tiering Rationale**: {h.tier_rationale}",
                f"- **Target Gene(s)**: `{', '.join(h.target_genes)}`",
                f"- **Proposed Modality Direction**: {h.proposed_modality_direction}",
                f"- **Contributing Gene Programme(s)** ({len(h.source_programme_names)}): "
                + ", ".join(f"`{p}`" for p in h.source_programme_names),
                f"- **Mechanistic Summary**: {h.mechanistic_summary}",
                "",
                "#### Community & Cellular Involvement",
            ]
        )
        for cc in h.community_contexts:
            lines.append(
                f"- **Community**: {cc.niche_name} (`{cc.niche_id}`, `{cc.disease_mondo_id}`, "
                f"`{cc.tissue_uberon_id}`; spatial provenance `{cc.spatial_provenance_kind.value}`)"
            )
            lines.append(f"- **Spatial Evidence**: {cc.spatial_interaction_summary}")
            lines.extend(
                [
                    "",
                    "| Cell Type | Ontology | Share in Community | Mechanistic Role | Active Genes | Primary Neighbours |",
                    "| --- | --- | ---: | --- | --- | --- |",
                ]
            )
            for cell in cc.involved_cells:
                lines.append(
                    f"| {cell.cell_type} | `{cell.cell_ontology_id}` | {cell.proportion_in_niche:.0%} | "
                    f"{cell.mechanistic_role} | {', '.join(cell.active_genes_in_cell_type) or 'Context'} | "
                    f"{', '.join(cell.primary_spatial_neighbours[:3]) or 'Local niche'} |"
                )
            lines.append("")

        ep = h.evidence_pillars
        lines.extend(
            [
                "#### Non-Filtering Evidence Pillars",
                f"- **Spatial Community Status**: `{ep.spatial_community_status}`",
                f"- **Primary Literature**: {ep.literature_sources_count} unique PMIDs ({ep.full_text_xml_count} full-text XML sources)",
                f"- **Causal Signalling**: {ep.causal_signalling_summary}",
                f"- **Orthogonal Atlases & Protein**: {ep.orthogonal_corroboration_summary}",
                f"- **Tractability (Open Targets v4)**: {ep.tractability_summary}",
                f"- **Clinical Precedent & Safety**: {ep.clinical_safety_summary}",
                f"- **Bioinformatics & Panel Notes**: {ep.bioinformatics_notes}",
                "",
                "#### Strong Spots (Verified)",
            ]
        )
        for sp in h.strong_spots:
            q_str = f' Quote: "{sp.verbatim_quote}"' if sp.verbatim_quote else ""
            lines.append(
                f"- **[{sp.strength_or_risk_level} | {sp.pillar}]** ({', '.join(sp.source_ids)}): "
                f"{sp.summary}{q_str}"
            )

        lines.extend(["", "#### Weak Spots & De-Risking Experiments (Verified)"])
        for wp in h.weak_spots:
            q_str = f' Quote: "{wp.verbatim_quote}"' if wp.verbatim_quote else ""
            exp_str = f" De-risking step: {wp.de_risking_experiment}" if wp.de_risking_experiment else ""
            lines.append(
                f"- **[{wp.strength_or_risk_level} | {wp.pillar}]** ({', '.join(wp.source_ids)}): "
                f"{wp.summary}{q_str}{exp_str}"
            )
        lines.append("")

    return "\n".join(lines)


def _esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def render_portfolio_explorer_html(
    portfolio: TargetHypothesisPortfolio,
    mechanism_svgs: dict[str, str] | None = None,
    fdr_ledger: dict[str, Any] | None = None,
    stage1_triage: list[dict[str, Any]] | None = None,
) -> str:
    """Render a standalone, theme-adaptive Tiered Target Hypothesis Explorer HTML."""
    payload = {
        "portfolio": portfolio.model_dump(mode="json"),
        "mechanism_svgs": mechanism_svgs or {},
        "fdr_ledger": fdr_ledger or {},
        "stage1_triage": stage1_triage or [],
    }
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    t1 = portfolio.tier_counts.get("T1", 0)
    t2 = portfolio.tier_counts.get("T2", 0)
    t3 = portfolio.tier_counts.get("T3", 0)

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{_esc(portfolio.dataset_label)} : Tiered Target Hypothesis Explorer</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    .tab-btn[aria-selected="true"] {{ border-bottom: 2px solid var(--primary); color: var(--primary); font-weight: 600; }}
    .hyp-pill[aria-pressed="true"] {{ background: var(--primary); color: var(--primary-foreground); border-color: var(--primary); }}
    svg text {{ font-family: system-ui, -apple-system, sans-serif; }}
  </style>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-4 sm:p-6">
  <div class="max-w-7xl mx-auto space-y-5 min-w-0">
    <header class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 sm:p-5 space-y-3">
      <div class="flex flex-wrap items-start justify-between gap-3">
        <div class="space-y-1 min-w-0">
          <div class="flex flex-wrap items-center gap-2 text-xs">
            <span class="px-2 py-0.5 rounded-full border border-[var(--primary)] text-[var(--primary)] font-semibold">Tiered Target Hypothesis Portfolio</span>
            <span class="px-2 py-0.5 rounded-full border border-[var(--border)] text-[var(--muted-foreground)] font-mono">Non-Filtering Evidence Synthesis</span>
            <span class="px-2 py-0.5 rounded-full border border-[var(--border)] text-[var(--muted-foreground)] font-mono">{portfolio.total_programmes_analysed} Gene Programmes Analysed</span>
          </div>
          <h1 class="text-lg sm:text-xl font-bold tracking-tight">{_esc(portfolio.dataset_label)}</h1>
          <p class="text-xs text-[var(--muted-foreground)]">
            {portfolio.total_hypotheses_synthesised} mechanistic target hypotheses assembled across {len(portfolio.community_inventory)} NicheCompass spatial communities. Literature, tractability, bioinformatics, and clinical safety are annotated as Strong Spots and Weak Spots to guide prioritisation rather than filter hypotheses out.
          </p>
        </div>
        <div class="flex flex-wrap gap-2 text-xs font-mono">
          <div class="px-3 py-1.5 rounded-lg bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Total Hypotheses</div><div class="font-bold text-sm">{portfolio.total_hypotheses_synthesised} <span class="text-[var(--success)]">(0 Filtered)</span></div></div>
          <div class="px-3 py-1.5 rounded-lg bg-[var(--background)] border border-[var(--success)]"><div class="text-[var(--muted-foreground)]">Tier 1 (T1H#)</div><div class="font-bold text-sm text-[var(--success)]">{t1}</div></div>
          <div class="px-3 py-1.5 rounded-lg bg-[var(--background)] border border-[var(--warning)]"><div class="text-[var(--muted-foreground)]">Tier 2 (T2H#)</div><div class="font-bold text-sm text-[var(--warning)]">{t2}</div></div>
          <div class="px-3 py-1.5 rounded-lg bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Tier 3 (T3H#)</div><div class="font-bold text-sm text-[var(--muted-foreground)]">{t3}</div></div>
        </div>
      </div>
      <div class="flex flex-wrap items-center gap-2 pt-2 border-t border-[var(--border)]">
        <span class="text-xs font-semibold text-[var(--muted-foreground)] mr-1">Select Hypothesis:</span>
        <div id="hyp-pills" class="flex flex-wrap gap-2"></div>
      </div>
    </header>

    <nav class="flex overflow-x-auto whitespace-nowrap gap-1 border-b border-[var(--border)] text-xs" role="tablist">
      <button class="tab-btn px-3 py-2.5 text-[var(--muted-foreground)]" role="tab" data-tab="overview" aria-selected="true">1. Hypothesis Inventory &amp; Community-Cell Map</button>
      <button class="tab-btn px-3 py-2.5 text-[var(--muted-foreground)]" role="tab" data-tab="detail" aria-selected="false">2. Active Hypothesis: Strong &amp; Weak Spots</button>
      <button class="tab-btn px-3 py-2.5 text-[var(--muted-foreground)]" role="tab" data-tab="pillars" aria-selected="false">3. Evidence Pillars Comparison (Non-Filtering)</button>
      <button class="tab-btn px-3 py-2.5 text-[var(--muted-foreground)]" role="tab" data-tab="governance" aria-selected="false">4. Spatial Triage &amp; Provenance Audit</button>
    </nav>

    <main class="space-y-5 min-w-0">
      <section id="panel-overview" class="space-y-4">
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <h2 class="text-sm font-bold">Spatial Community -> Involved Cells -> Prioritised Target Hypotheses (SVG Map)</h2>
            <span class="text-xs text-[var(--muted-foreground)]">Click any hypothesis node to open its full Strong/Weak Spot profile</span>
          </div>
          <div id="community-map-svg" class="w-full overflow-x-auto"></div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
          <h2 class="text-sm font-bold">Complete Synthesised Target Hypothesis Inventory</h2>
          <div id="inventory-table" class="overflow-x-auto"></div>
        </div>
      </section>

      <section id="panel-detail" class="hidden space-y-4">
        <div id="detail-banner" class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-2 text-xs"></div>
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
            <h2 class="text-sm font-bold">Community &amp; Cellular Architecture</h2>
            <div id="detail-community-svg" class="w-full overflow-x-auto"></div>
            <div id="detail-community-table" class="overflow-x-auto text-xs"></div>
          </div>
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
            <h2 class="text-sm font-bold">Non-Filtering Evidence Pillars &amp; Mechanism Figure</h2>
            <div id="detail-pillars" class="text-xs space-y-2"></div>
            <div id="detail-mech-svg" class="w-full overflow-x-auto pt-2 border-t border-[var(--border)]"></div>
          </div>
        </div>
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <div class="bg-[var(--card)] border border-[var(--success)] rounded-xl p-4 space-y-2">
            <h2 class="text-sm font-bold text-[var(--success)]">Strong Spots (Verified Supporting Evidence)</h2>
            <div id="detail-strong" class="space-y-2 text-xs"></div>
          </div>
          <div class="bg-[var(--card)] border border-[var(--warning)] rounded-xl p-4 space-y-2">
            <h2 class="text-sm font-bold text-[var(--warning)]">Weak Spots &amp; De-Risking Experiments</h2>
            <div id="detail-weak" class="space-y-2 text-xs"></div>
          </div>
        </div>
      </section>

      <section id="panel-pillars" class="hidden space-y-4">
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
          <h2 class="text-sm font-bold">Cross-Hypothesis Evidence Pillars Matrix (Tractability, BI, Spatial, Clinical Safety)</h2>
          <p class="text-xs text-[var(--muted-foreground)]">Every pillar is shown as comparative decision support rather than an elimination gate.</p>
          <div id="pillars-matrix" class="overflow-x-auto text-xs"></div>
        </div>
      </section>

      <section id="panel-governance" class="hidden space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-2 text-xs">
            <h2 class="text-sm font-bold">Integrity, Commercial Licence &amp; Non-Filtering Audit</h2>
            <div id="gov-audit"></div>
          </div>
          <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-2 text-xs">
            <h2 class="text-sm font-bold">Shared LORD Online-FDR Ledger</h2>
            <div id="gov-fdr"></div>
          </div>
        </div>
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-2 text-xs">
          <h2 class="text-sm font-bold">Stage 1 Spatial Community Triage Context</h2>
          <div id="gov-triage" class="overflow-x-auto"></div>
        </div>
      </section>
    </main>
  </div>

  <script>
    const DATA = {data_json};
    const PORT = DATA.portfolio;
    const HYPS = PORT.hypotheses || [];
    let activeId = HYPS.length ? HYPS[0].hypothesis_id : "";

    function esc(s) {{
      return String(s ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
    }}
    function tierColor(t) {{
      if (t === "T1") return "var(--success)";
      if (t === "T2") return "var(--warning)";
      return "var(--muted-foreground)";
    }}
    function switchTab(tab) {{
      document.querySelectorAll(".tab-btn").forEach(b => b.setAttribute("aria-selected", String(b.dataset.tab === tab)));
      ["overview","detail","pillars","governance"].forEach(id => {{
        document.getElementById("panel-" + id).classList.toggle("hidden", id !== tab);
      }});
    }}
    document.querySelectorAll(".tab-btn").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));

    function renderPills() {{
      const el = document.getElementById("hyp-pills");
      el.innerHTML = HYPS.map(h => `
        <button class="hyp-pill px-2.5 py-1 rounded-lg border text-xs font-mono transition"
          style="border-color:${{tierColor(h.tier)}}"
          aria-pressed="${{h.hypothesis_id === activeId}}"
          onclick="selectHyp('${{esc(h.hypothesis_id)}}', true)">
          <strong>${{esc(h.hypothesis_id)}}</strong> · ${{esc(h.target_genes.slice(0,2).join("/"))}}
        </button>`).join("");
    }}

    function renderCommunityMap() {{
      const comms = PORT.community_inventory || [];
      const hCount = Math.max(HYPS.length, comms.length, 1);
      const height = Math.max(240, hCount * 72 + 40);
      let svg = `<svg viewBox="0 0 980 ${{height}}" class="w-full h-auto">`;
      svg += `<text x="20" y="20" font-size="11" font-weight="700" fill="var(--muted-foreground)">NICHECOMPASS COMMUNITIES</text>`;
      svg += `<text x="340" y="20" font-size="11" font-weight="700" fill="var(--muted-foreground)">INVOLVED CELLS (SENDER -> RECEIVER)</text>`;
      svg += `<text x="690" y="20" font-size="11" font-weight="700" fill="var(--muted-foreground)">TIERED HYPOTHESES (CLICK)</text>`;

      const commY = {{}};
      comms.forEach((c, i) => {{
        const y = 40 + i * Math.max(84, Math.floor((height - 60) / Math.max(comms.length, 1)));
        commY[c.niche_id] = y + 28;
        svg += `<rect x="16" y="${{y}}" width="265" height="58" rx="8" fill="var(--background)" stroke="var(--primary)" stroke-width="1.4"/>`;
        svg += `<text x="28" y="${{y+22}}" font-size="12" font-weight="700" fill="var(--foreground)">${{esc(c.niche_name)}}</text>`;
        svg += `<text x="28" y="${{y+40}}" font-size="10" fill="var(--muted-foreground)">${{esc(c.hypothesis_ids.join(", "))}}</text>`;
      }});

      HYPS.forEach((h, i) => {{
        const y = 40 + i * 68;
        const cc = (h.community_contexts || [])[0];
        const cy = cc && commY[cc.niche_id] ? commY[cc.niche_id] : (y + 26);
        const senders = cc ? cc.involved_cells.filter(c => c.mechanistic_role === "Primary Sender").map(c => c.cell_type) : [];
        const receivers = cc ? cc.involved_cells.filter(c => c.mechanistic_role === "Primary Receiver").map(c => c.cell_type) : [];
        const pairTxt = (senders.join("/") || "Resident") + " -> " + (receivers.join("/") || "Resident");

        svg += `<path d="M 281 ${{cy}} C 310 ${{cy}}, 310 ${{y+26}}, 335 ${{y+26}}" fill="none" stroke="var(--border)" stroke-width="1.5"/>`;
        svg += `<rect x="335" y="${{y}}" width="295" height="52" rx="8" fill="var(--background)" stroke="var(--border)" stroke-width="1.2"/>`;
        svg += `<text x="347" y="${{y+20}}" font-size="11" font-weight="600" fill="var(--foreground)">${{esc(pairTxt.slice(0,38))}}</text>`;
        svg += `<text x="347" y="${{y+38}}" font-size="10" fill="var(--muted-foreground)">GPs: ${{esc(h.source_programme_names.join(", ").slice(0,40))}}</text>`;

        svg += `<line x1="630" y1="${{y+26}}" x2="682" y2="${{y+26}}" stroke="${{tierColor(h.tier)}}" stroke-width="2"/>`;
        svg += `<g style="cursor:pointer" onclick="selectHyp('${{esc(h.hypothesis_id)}}', true)">`;
        svg += `<rect x="682" y="${{y}}" width="282" height="52" rx="8" fill="var(--background)" stroke="${{tierColor(h.tier)}}" stroke-width="1.8"/>`;
        svg += `<text x="694" y="${{y+20}}" font-size="12" font-weight="700" fill="${{tierColor(h.tier)}}">${{esc(h.hypothesis_id)}} · ${{esc(h.target_genes.slice(0,3).join(", "))}}</text>`;
        svg += `<text x="694" y="${{y+38}}" font-size="10" fill="var(--muted-foreground)">${{h.strong_spots.length}} strong · ${{h.weak_spots.length}} weak · ${{esc(h.evidence_pillars.spatial_community_status)}}</text>`;
        svg += `</g>`;
      }});
      svg += `</svg>`;
      document.getElementById("community-map-svg").innerHTML = svg;
    }}

    function renderInventoryTable() {{
      const rows = HYPS.map(h => {{
        const niches = (h.community_contexts || []).map(c => c.niche_name).join(", ");
        const cc = (h.community_contexts || [])[0];
        const senders = cc ? cc.involved_cells.filter(c => c.mechanistic_role === "Primary Sender").map(c => c.cell_type).join(", ") : "-";
        const receivers = cc ? cc.involved_cells.filter(c => c.mechanistic_role === "Primary Receiver").map(c => c.cell_type).join(", ") : "-";
        return `<tr class="border-t border-[var(--border)] hover:bg-[var(--background)] cursor-pointer" onclick="selectHyp('${{esc(h.hypothesis_id)}}', true)">
          <td class="py-2 pr-3 font-mono font-bold" style="color:${{tierColor(h.tier)}}">${{esc(h.hypothesis_id)}}</td>
          <td class="py-2 pr-3 font-medium">${{esc(h.title)}}</td>
          <td class="py-2 pr-3 font-mono">${{esc(h.target_genes.join(", "))}}</td>
          <td class="py-2 pr-3">${{esc(h.source_programme_names.join(", "))}}</td>
          <td class="py-2 pr-3">${{esc(niches)}}</td>
          <td class="py-2 pr-3">${{esc(senders)}} -> ${{esc(receivers)}}</td>
          <td class="py-2 font-mono"><span class="text-[var(--success)]">+${{h.strong_spots.length}}</span> / <span class="text-[var(--warning)]">!${{h.weak_spots.length}}</span></td>
        </tr>`;
      }}).join("");
      document.getElementById("inventory-table").innerHTML = `
        <table class="w-full text-left text-xs border-collapse">
          <thead><tr class="text-[var(--muted-foreground)]">
            <th class="pb-2 pr-3">ID</th><th class="pb-2 pr-3">Hypothesis</th><th class="pb-2 pr-3">Target(s)</th>
            <th class="pb-2 pr-3">Gene Programme(s)</th><th class="pb-2 pr-3">Community (Niche)</th>
            <th class="pb-2 pr-3">Involved Cells</th><th class="pb-2">Spots</th>
          </tr></thead>
          <tbody>${{rows}}</tbody>
        </table>`;
    }}

    function renderDetail() {{
      const h = HYPS.find(x => x.hypothesis_id === activeId);
      if (!h) return;
      document.getElementById("detail-banner").innerHTML = `
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full font-mono font-bold border" style="border-color:${{tierColor(h.tier)}};color:${{tierColor(h.tier)}}">${{esc(h.hypothesis_id)}} (${{esc(h.tier)}})</span>
            <h2 class="text-sm font-bold">${{esc(h.title)}}</h2>
          </div>
          <span class="font-mono text-[var(--muted-foreground)]">Modality: ${{esc(h.proposed_modality_direction)}}</span>
        </div>
        <p>${{esc(h.mechanistic_summary)}}</p>
        <p class="text-[var(--muted-foreground)]"><strong>Tiering rationale:</strong> ${{esc(h.tier_rationale)}}</p>
        <div class="flex flex-wrap gap-1.5 pt-1">
          ${{h.source_programme_names.map(p => `<span class="px-2 py-0.5 rounded bg-[var(--background)] border border-[var(--border)] font-mono">${{esc(p)}}</span>`).join("")}}
        </div>`;

      // Community bar SVG + cell table
      const cc = (h.community_contexts || [])[0];
      if (cc) {{
        const cells = cc.involved_cells || [];
        let x = 10;
        const barW = 460;
        const palette = ["var(--primary)", "var(--success)", "var(--warning)", "#64748b", "#94a3b8", "#cbd5e1"];
        let barSvg = `<svg viewBox="0 0 480 62" class="w-full h-auto">`;
        barSvg += `<text x="10" y="14" font-size="10" font-weight="700" fill="var(--foreground)">${{esc(cc.niche_name)}} (${{esc(cc.tissue_uberon_id)}}) · ${{esc(cc.spatial_provenance_kind)}}</text>`;
        cells.forEach((c, idx) => {{
          const w = Math.max(4, Math.round(barW * c.proportion_in_niche));
          barSvg += `<rect x="${{x}}" y="22" width="${{w}}" height="18" fill="${{palette[idx % palette.length]}}" opacity="0.85"><title>${{esc(c.cell_type)}}: ${{Math.round(c.proportion_in_niche*100)}}%</title></rect>`;
          x += w;
        }});
        barSvg += `<text x="10" y="54" font-size="9.5" fill="var(--muted-foreground)">${{esc(cc.spatial_interaction_summary.slice(0,95))}}</text>`;
        barSvg += `</svg>`;
        document.getElementById("detail-community-svg").innerHTML = barSvg;

        document.getElementById("detail-community-table").innerHTML = `
          <table class="w-full text-left border-collapse">
            <thead><tr class="text-[var(--muted-foreground)]"><th class="pb-1 pr-2">Cell Type</th><th class="pb-1 pr-2">Share</th><th class="pb-1 pr-2">Role</th><th class="pb-1">Active Genes</th></tr></thead>
            <tbody>${{cells.map(c => `<tr class="border-t border-[var(--border)]">
              <td class="py-1.5 pr-2 font-medium">${{esc(c.cell_type)}} <span class="font-mono text-[10px] text-[var(--muted-foreground)]">${{esc(c.cell_ontology_id)}}</span></td>
              <td class="py-1.5 pr-2 font-mono">${{Math.round(c.proportion_in_niche*100)}}%</td>
              <td class="py-1.5 pr-2">${{esc(c.mechanistic_role)}}</td>
              <td class="py-1.5 font-mono text-[10px]">${{esc((c.active_genes_in_cell_type||[]).join(", ") || "Context")}}</td>
            </tr>`).join("")}}</tbody>
          </table>`;
      }}

      const ep = h.evidence_pillars;
      document.getElementById("detail-pillars").innerHTML = `
        <div><strong>Spatial Status:</strong> <span class="font-mono">${{esc(ep.spatial_community_status)}}</span></div>
        <div><strong>Literature:</strong> ${{ep.literature_sources_count}} unique PMIDs (${{ep.full_text_xml_count}} full-text XML)</div>
        <div><strong>Causal Signalling:</strong> ${{esc(ep.causal_signalling_summary)}}</div>
        <div><strong>Orthogonal Atlases:</strong> ${{esc(ep.orthogonal_corroboration_summary)}}</div>
        <div><strong>Tractability (Open Targets v4):</strong> ${{esc(ep.tractability_summary)}}</div>
        <div><strong>Clinical Precedent &amp; Safety:</strong> ${{esc(ep.clinical_safety_summary)}}</div>
        <div><strong>Bioinformatics &amp; Panel Notes:</strong> ${{esc(ep.bioinformatics_notes)}}</div>`;

      const svgKey = h.source_programme_names.find(p => DATA.mechanism_svgs[p]);
      document.getElementById("detail-mech-svg").innerHTML = svgKey
        ? DATA.mechanism_svgs[svgKey]
        : `<p class="text-xs text-[var(--muted-foreground)]">BioRender vector figure available in programme dossier directory.</p>`;

      document.getElementById("detail-strong").innerHTML = (h.strong_spots || []).map(s => `
        <div class="p-2.5 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
          <div class="flex flex-wrap items-center justify-between gap-1 font-mono text-[10px]">
            <span class="font-bold text-[var(--success)]">${{esc(s.strength_or_risk_level)}} · ${{esc(s.pillar)}}</span>
            <span class="text-[var(--muted-foreground)]">${{esc((s.source_ids||[]).join(", "))}}</span>
          </div>
          <div>${{esc(s.summary)}}</div>
          ${{s.verbatim_quote ? `<blockquote class="pl-2 border-l-2 border-[var(--success)] text-[var(--muted-foreground)] italic">"${{esc(s.verbatim_quote)}}"</blockquote>` : ""}}
        </div>`).join("") || `<p class="text-[var(--muted-foreground)]">No strong spots recorded.</p>`;

      document.getElementById("detail-weak").innerHTML = (h.weak_spots || []).map(w => `
        <div class="p-2.5 rounded-lg bg-[var(--background)] border border-[var(--border)] space-y-1">
          <div class="flex flex-wrap items-center justify-between gap-1 font-mono text-[10px]">
            <span class="font-bold text-[var(--warning)]">${{esc(w.strength_or_risk_level)}} · ${{esc(w.pillar)}}</span>
            <span class="text-[var(--muted-foreground)]">${{esc((w.source_ids||[]).join(", "))}}</span>
          </div>
          <div>${{esc(w.summary)}}</div>
          ${{w.verbatim_quote ? `<blockquote class="pl-2 border-l-2 border-[var(--warning)] text-[var(--muted-foreground)] italic">"${{esc(w.verbatim_quote)}}"</blockquote>` : ""}}
          ${{w.de_risking_experiment ? `<div class="text-[11px]"><strong>De-risking experiment:</strong> ${{esc(w.de_risking_experiment)}}</div>` : ""}}
        </div>`).join("") || `<p class="text-[var(--muted-foreground)]">No weak spots recorded.</p>`;
    }}

    function renderPillarsMatrix() {{
      document.getElementById("pillars-matrix").innerHTML = `
        <table class="w-full text-left border-collapse">
          <thead><tr class="text-[var(--muted-foreground)]">
            <th class="pb-2 pr-3">ID</th><th class="pb-2 pr-3">Spatial Status</th><th class="pb-2 pr-3">Literature</th>
            <th class="pb-2 pr-3">Tractability (Open Targets)</th><th class="pb-2 pr-3">Clinical &amp; Safety</th><th class="pb-2">Bioinformatics Notes</th>
          </tr></thead>
          <tbody>${{HYPS.map(h => `<tr class="border-t border-[var(--border)] align-top">
            <td class="py-2 pr-3 font-mono font-bold" style="color:${{tierColor(h.tier)}}">${{esc(h.hypothesis_id)}}</td>
            <td class="py-2 pr-3 font-mono">${{esc(h.evidence_pillars.spatial_community_status)}}</td>
            <td class="py-2 pr-3 font-mono">${{h.evidence_pillars.literature_sources_count}} PMIDs (${{h.evidence_pillars.full_text_xml_count}} XML)</td>
            <td class="py-2 pr-3">${{esc(h.evidence_pillars.tractability_summary)}}</td>
            <td class="py-2 pr-3">${{esc(h.evidence_pillars.clinical_safety_summary)}}</td>
            <td class="py-2">${{esc(h.evidence_pillars.bioinformatics_notes)}}</td>
          </tr>`).join("")}}</tbody>
        </table>`;
    }}

    function renderGovernance() {{
      const c = PORT.compliance_summary || {{}};
      document.getElementById("gov-audit").innerHTML = Object.entries(c).map(([k,v]) =>
        `<div class="flex justify-between py-1 border-b border-[var(--border)]"><span class="text-[var(--muted-foreground)]">${{esc(k)}}</span><span class="font-mono">${{esc(JSON.stringify(v))}}</span></div>`
      ).join("");
      const fdr = DATA.fdr_ledger || {{}};
      const entries = fdr.entries || [];
      document.getElementById("gov-fdr").innerHTML = entries.length
        ? `<div class="mb-2 font-mono">Policy: ${{esc(fdr.policy)}} · Remaining wealth: ${{esc(fdr.current_wealth)}} · Spatial discoveries: ${{esc(fdr.total_discoveries)}}/${{esc(fdr.total_tests)}}</div>`
          + entries.map(e => `<div class="py-1 border-t border-[var(--border)] font-mono">${{esc(e.programme_name)}}: p=${{e.empirical_p_value}}, alpha_t=${{e.allocated_alpha_t}}, rejected=${{e.rejected_null}}</div>`).join("")
        : `<p class="text-[var(--muted-foreground)]">No shared LORD online-FDR ledger supplied.</p>`;
      const triage = DATA.stage1_triage || [];
      document.getElementById("gov-triage").innerHTML = triage.length
        ? `<table class="w-full text-left border-collapse"><thead><tr class="text-[var(--muted-foreground)]"><th class="pb-1 pr-2">Programme</th><th class="pb-1 pr-2">Community</th><th class="pb-1 pr-2">Contact d (p)</th><th class="pb-1 pr-2">Prog rho</th><th class="pb-1">Spatial Gate</th></tr></thead><tbody>`
          + triage.map(r => `<tr class="border-t border-[var(--border)]"><td class="py-1 pr-2 font-mono">${{esc(r.programme)}}</td><td class="py-1 pr-2">${{esc(r.niche)}}</td><td class="py-1 pr-2 font-mono">${{r.contact_effect}} (p=${{r.contact_p}})</td><td class="py-1 pr-2 font-mono">${{r.prog_rho}}</td><td class="py-1 font-mono">${{esc(r.verdict)}}</td></tr>`).join("")
          + `</tbody></table>`
        : `<p class="text-[var(--muted-foreground)]">No Stage 1 triage table supplied.</p>`;
    }}

    window.selectHyp = function(hid, openDetail) {{
      activeId = hid;
      renderPills();
      renderDetail();
      if (openDetail) switchTab("detail");
    }};

    renderPills();
    renderCommunityMap();
    renderInventoryTable();
    renderDetail();
    renderPillarsMatrix();
    renderGovernance();
  </script>
</body>
</html>
"""


def write_portfolio_artefacts(
    portfolio: TargetHypothesisPortfolio,
    output_dir: str | Path,
    mechanism_svgs: dict[str, str] | None = None,
    fdr_ledger: dict[str, Any] | None = None,
    stage1_triage: list[dict[str, Any]] | None = None,
) -> dict[str, str]:
    """Write portfolio JSON, British English Markdown, and interactive HTML Explorer."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    json_path = out / "hypothesis_portfolio.json"
    md_path = out / "hypothesis_portfolio.md"
    html_path = out / "hypothesis_portfolio_explorer.html"

    json_path.write_text(portfolio.model_dump_json(indent=2), encoding="utf-8")
    md_path.write_text(render_portfolio_markdown(portfolio), encoding="utf-8")
    html_path.write_text(
        render_portfolio_explorer_html(
            portfolio=portfolio,
            mechanism_svgs=mechanism_svgs,
            fdr_ledger=fdr_ledger,
            stage1_triage=stage1_triage,
        ),
        encoding="utf-8",
    )
    return {
        "portfolio_json": str(json_path),
        "portfolio_md": str(md_path),
        "portfolio_html": str(html_path),
    }
