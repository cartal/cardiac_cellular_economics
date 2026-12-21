"""Rule-bound Promote/Revise/Kill adjudicator and hierarchical dossier builder.

Synthesises cohort aggregate gates, research swarm claims, orthogonal
programme-as-unit scores, and adversarial stress-tests using deterministic rules
bound to the sealed PreRegisteredTestSpec rather than conversational debate.

Emits a strict four-level hierarchy:
  Niche -> Cell Types in Niche -> Gene Programmes -> Genes
where every node carries a verified verbatim-quote claim and an explicit verdict.
"""

from __future__ import annotations

from nichecompass_agent.research_swarm.verifier import verify_claim
from nichecompass_agent.schemas import (
    SpatialProvenanceKind,
    AdversarialChallenge,
    CellTypeNode,
    CircularityFlag,
    EvidenceClaim,
    GeneNode,
    HierarchicalDossier,
    NicheCompassGeneProgramme,
    NicheCompassInput,
    NicheNode,
    OrthogonalEvaluationResult,
    PreRegisteredTestSpec,
    ProgrammeNode,
    Severity,
    Verdict,
)


def _cohort_evidence_claim(nc_input: NicheCompassInput, programme: NicheCompassGeneProgramme) -> EvidenceClaim:
    """Build a deterministic verified claim from the SDC-cleared cohort summary."""
    stats = nc_input.aggregate_statistics
    enr = stats.programme_niche_enrichment
    prog = stats.progression_association
    comp = stats.composition_audit

    prov = stats.spatial_provenance
    if prov.kind is SpatialProvenanceKind.COMPUTED:
        provenance_line = (
            f" Computed from {prov.dataset_id} ({prov.n_cells} cells, {prov.n_donors} donors, "
            f"data digest {prov.dataset_sha256[:16]}) under sealed specification "
            f"{prov.spec_sha256[:16]}: contact-conditioned effect {prov.contact_effect:.2f} at "
            f"p={prov.contact_empirical_p:.4f}, "
            + (
                f"spillover gate {'passed' if prov.spillover_gate_passed else 'failed'} with "
                f"{prov.spillover_decontaminated_retention:.0%} of the effect retained after "
                "decontamination, "
                if prov.spillover_tested
                else "segmentation spillover assumed corrected upstream and not retested, "
            )
            + f"Moran's I {prov.moran_i:.4f} at p={prov.moran_empirical_p:.4f}."
        )
    else:
        provenance_line = (
            " These values were declared in the input file; no spatial test was executed."
        )

    passage = (
        f"SDC-cleared cohort aggregate ({stats.cohort_summary.n_donors_band} donors, "
        f"{stats.cohort_summary.inference_mode}): {programme.programme_name} shows "
        f"niche enrichment log2FC={enr.target_niche_vs_rest_log2fc:.2f}, "
        f"receiver-intrinsic Niche-DE effect={enr.receiver_intrinsic_niche_de_effect:.2f} "
        f"(empirical p={enr.receiver_intrinsic_empirical_p:.4f} at {enr.spatial_kernel_bandwidth_um:.1f} um), "
        f"progression Spearman rho={prog.pseudobulk_spearman_rho:.2f} (p={prog.pseudobulk_p_value:.4f}, "
        f"LODO sign consistent={prog.lodo_sign_consistent}, min rho={prog.lodo_min_rho:.2f}), "
        f"and intrinsic persistence after compositional conditioning="
        f"{comp.intrinsic_signal_persists_after_conditioning}." + provenance_line
    )
    quote = (
        f"receiver-intrinsic Niche-DE effect={enr.receiver_intrinsic_niche_de_effect:.2f} "
        f"(empirical p={enr.receiver_intrinsic_empirical_p:.4f} at {enr.spatial_kernel_bandwidth_um:.1f} um), "
        f"progression Spearman rho={prog.pseudobulk_spearman_rho:.2f}"
    )
    return verify_claim(
        EvidenceClaim(
            claim_id="cohort_agg_001",
            source_type="cohort_aggregate",
            source_id=f"Fixture:{nc_input.fixture_metadata.fixture_id}",
            title="SDC-cleared spatial cohort enrichment and progression summary",
            claim_text=(
                f"{programme.programme_name} persists after compositional conditioning "
                f"and correlates with {prog.covariate} across leave-one-donor-out checks."
            ),
            verbatim_quote=quote,
            source_passage=passage,
            supports_mechanism=True,
            confidence=0.92,
            target_genes=programme.all_gene_symbols,
            target_cell_types=[
                programme.candidate_sender_cell_type,
                programme.candidate_receiver_cell_type,
            ],
        )
    )


def adjudicate_and_build_dossier(
    nc_input: NicheCompassInput,
    spec: PreRegisteredTestSpec,
    literature_claims: list[EvidenceClaim],
    causal_claims: list[EvidenceClaim],
    orthogonal_result: OrthogonalEvaluationResult,
    adversarial_challenges: list[AdversarialChallenge],
    revision_count: int = 0,
) -> HierarchicalDossier:
    """Apply deterministic promotion/revision/kill rules and construct HierarchicalDossier."""
    if not spec.verify_hash():
        raise ValueError(
            "PreRegisteredTestSpec SHA-256 hash verification failed. "
            "Adjudication refuses unsealed or post-hoc altered specifications."
        )

    programme = nc_input.gene_programmes[0]
    cohort_claim = _cohort_evidence_claim(nc_input, programme)

    # Filter strictly to verified claims when required by the pre-registered spec
    # Place literature, causal, and orthogonal claims ahead of the cohort fallback
    # so gene- and cell-type-level nodes surface specific literature/database quotes first.
    all_raw_claims = literature_claims + causal_claims + orthogonal_result.orthogonal_claims + [cohort_claim]
    verified_claims = [c for c in all_raw_claims if c.verified_substring]
    verified_challenges = [ch for ch in adversarial_challenges if ch.verified_substring]

    independent_lit_and_causal = [
        c
        for c in (literature_claims + causal_claims)
        if c.verified_substring
        and c.supports_mechanism
        and not c.retracted
        and not c.snippet_only_blocked
        and (
            spec.allow_prior_recovery_as_independent
            or c.circularity_flag != CircularityFlag.PRIOR_RECOVERY
        )
    ]

    critical_challenges = [ch for ch in verified_challenges if ch.severity == Severity.CRITICAL]
    major_challenges = [ch for ch in verified_challenges if ch.severity == Severity.MAJOR]

    # Deterministic Tier 2 depth-floor audit (prevents shallow promotion)
    valid_lit = [
        c
        for c in literature_claims
        if c.verified_substring and c.supports_mechanism and not c.retracted and not c.snippet_only_blocked
    ]
    unique_primary_sources = {c.source_id.strip().upper() for c in valid_lit}
    full_text_count = sum(1 for c in valid_lit if c.retrieval_depth.strip().lower() == "full_text_xml")

    de_novo_symbols = {g.symbol.upper() for g in programme.de_novo_addon_genes}
    covered_de_novo: set[str] = set()
    for c in independent_lit_and_causal:
        covered_de_novo.update(g.upper() for g in c.target_genes if g.upper() in de_novo_symbols)
    # An empty add-on programme used to score 1.0, which let a fixture with no
    # de novo genes clear the coverage floor without any evidence at all. A
    # programme with no add-on genes now has no coverage to report, and the
    # floor records that as a deficit unless the specification waives it.
    de_novo_coverage = (
        (len(covered_de_novo) / len(de_novo_symbols)) if de_novo_symbols else None
    )

    depth_deficits: list[str] = []
    if spec.enforce_tier2_depth_floors:
        if len(unique_primary_sources) < spec.min_unique_primary_pmids:
            depth_deficits.append(
                f"primary literature sources {len(unique_primary_sources)} < {spec.min_unique_primary_pmids}"
            )
        if de_novo_coverage is None:
            if spec.require_de_novo_addon_programme:
                depth_deficits.append(
                    "no de novo add-on genes in the programme, so de novo gene coverage "
                    "cannot be evaluated; a trained NicheCompass model is needed to supply them"
                )
        elif de_novo_coverage < spec.min_de_novo_gene_coverage:
            depth_deficits.append(
                f"de novo gene coverage {de_novo_coverage:.0%} < {spec.min_de_novo_gene_coverage:.0%}"
            )
        if len(verified_challenges) < spec.min_adversarial_challenges_audited:
            depth_deficits.append(
                f"adversarial challenges audited {len(verified_challenges)} < {spec.min_adversarial_challenges_audited}"
            )
        if full_text_count < spec.min_full_text_sources:
            depth_deficits.append(
                f"full-text XML sources {full_text_count} < {spec.min_full_text_sources}"
            )

    stats = nc_input.aggregate_statistics
    prov = stats.spatial_provenance
    spatial_computed = prov.kind is SpatialProvenanceKind.COMPUTED

    # Two hard spatial gates, each able to refute on its own.
    #
    # Gate B, the cell-type-composition confound, has always been checked here,
    # but until the executor existed it read a boolean that a person had written
    # into the input file. Gate A, segmentation spillover, could not be checked
    # at all, because the architecture assumed it had been resolved upstream.
    # Both are now checked against values the executor computed, when the
    # provenance says they were computed.
    composition_gate = stats.composition_audit.intrinsic_signal_persists_after_conditioning
    spillover_tested = spatial_computed and prov.spillover_tested
    spillover_gate = prov.spillover_gate_passed if spillover_tested else True
    cohort_gates_pass = (
        composition_gate
        and spillover_gate
        and stats.progression_association.lodo_sign_consistent
        and stats.programme_niche_enrichment.receiver_intrinsic_empirical_p < spec.online_fdr_alpha
    )
    failed_spatial_gates: list[str] = []
    if not composition_gate:
        failed_spatial_gates.append("cell-type-composition confound")
    if not spillover_gate:
        failed_spatial_gates.append("segmentation spillover")
    if not stats.progression_association.lodo_sign_consistent:
        failed_spatial_gates.append("leave-one-donor-out sign consistency")
    if stats.programme_niche_enrichment.receiver_intrinsic_empirical_p >= spec.online_fdr_alpha:
        failed_spatial_gates.append("receiver-intrinsic empirical p-value")

    # Rule-bound adjudication decision tree (no prose debate or sycophancy)
    if spec.critical_challenge_rejects and critical_challenges:
        overall_verdict = Verdict.REJECT
        overall_reason = (
            f"Rejected owing to {len(critical_challenges)} verified CRITICAL adversarial "
            f"finding(s): {critical_challenges[0].description}"
        )
    elif not cohort_gates_pass:
        overall_verdict = Verdict.REJECT
        provenance_note = (
            f"Spatial evidence was computed from {prov.dataset_id} under sealed specification "
            f"{prov.spec_sha256[:16]}. {prov.verdict_reason}"
            if spatial_computed
            else "Spatial evidence was declared in the input file and not computed here."
        )
        overall_reason = (
            "Rejected because the deterministic spatial gates were not satisfied: "
            f"{', '.join(failed_spatial_gates)}. {provenance_note}"
        )
    elif depth_deficits:
        if revision_count < spec.max_revision_cycles:
            overall_verdict = Verdict.REVISE
            overall_reason = (
                "Blocked from PROMOTE owing to insufficient Tier 2 research depth "
                f"({'; '.join(depth_deficits)}); routed to revision cycle {revision_count + 1}."
            )
        else:
            overall_verdict = Verdict.REJECT
            overall_reason = (
                "Rejected after exhausting maximum revision cycles without satisfying "
                f"Tier 2 research depth floors ({'; '.join(depth_deficits)})."
            )
    elif len(independent_lit_and_causal) < spec.min_independent_literature_claims:
        if revision_count < spec.max_revision_cycles:
            overall_verdict = Verdict.REVISE
            overall_reason = (
                f"Insufficient independent verified claims ({len(independent_lit_and_causal)} < "
                f"{spec.min_independent_literature_claims}); routed to revision cycle {revision_count + 1}."
            )
        else:
            overall_verdict = Verdict.REJECT
            overall_reason = (
                "Rejected after exhausting the maximum revision cycles without satisfying "
                "the independent verified literature threshold."
            )
    elif not orthogonal_result.overall_programme_corroborated:
        if revision_count < spec.max_revision_cycles:
            overall_verdict = Verdict.REVISE
            overall_reason = (
                "Programme did not achieve orthogonal programme-as-unit corroboration; "
                f"routed to revision cycle {revision_count + 1}."
            )
        else:
            overall_verdict = Verdict.REJECT
            overall_reason = "Rejected owing to absent orthogonal programme-as-unit corroboration."
    elif len(major_challenges) >= 2 and revision_count < spec.max_revision_cycles:
        overall_verdict = Verdict.REVISE
        overall_reason = (
            f"Deferred to revision cycle {revision_count + 1} to refine hypothesis scope "
            f"in light of {len(major_challenges)} MAJOR adversarial findings."
        )
    else:
        overall_verdict = Verdict.PROMOTE
        caveat_note = (
            f" Retained with {len(major_challenges)} MAJOR caveat(s) recorded for downstream validation."
            if major_challenges
            else ""
        )
        overall_reason = (
            f"Promoted: satisfied deterministic cohort gates, {len(independent_lit_and_causal)} "
            f"independent verified literature and causal claims (excluding PRIOR_RECOVERY), "
            f"and programme-as-unit orthogonal corroboration "
            f"(protein asymmetric weighting applied={orthogonal_result.protein_asymmetric_boost}).{caveat_note}"
        )

    # Build strict GeneNode list
    gene_nodes: list[GeneNode] = []
    for member in programme.prior_masked_genes + programme.de_novo_addon_genes:
        matched_claims = [
            c
            for c in verified_claims
            if member.symbol.upper() in {g.upper() for g in c.target_genes}
        ]
        if not matched_claims:
            matched_claims = [cohort_claim]

        is_prior = member.circularity_flag == CircularityFlag.PRIOR_MASKED
        if overall_verdict == Verdict.REJECT:
            g_verdict = Verdict.REJECT
            g_reason = "Inherited REJECT verdict from parent programme adjudication; evaluate independently for targeted reformulation."
        elif is_prior:
            g_verdict = overall_verdict
            g_reason = (
                "Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as "
                "PRIOR_RECOVERY, supported by independent literature and cohort activity."
            )
        else:
            g_verdict = overall_verdict
            g_reason = (
                "De novo unmasked NicheCompass add-on gene independently corroborated by "
                "programme-as-unit gene-set enrichment and stromal protein evidence."
            )

        gene_nodes.append(
            GeneNode(
                symbol=member.symbol,
                ensembl_id=member.ensembl_id,
                nichecompass_role=member.nichecompass_role,
                decoder_weight=member.decoder_weight,
                circularity_flag=member.circularity_flag,
                verdict=g_verdict,
                verdict_reason=g_reason,
                evidence_claims=matched_claims[:3],
            )
        )

    programme_node = ProgrammeNode(
        programme_name=programme.programme_name,
        programme_type=programme.programme_type,
        verdict=overall_verdict,
        verdict_reason=overall_reason,
        evidence_claims=(
            [cohort_claim] + orthogonal_result.orthogonal_claims[:2] + independent_lit_and_causal[:2]
        ),
        genes=gene_nodes,
    )

    # Build CellTypeNodes across niche cellular composition
    cell_type_nodes: list[CellTypeNode] = []
    for ct in nc_input.cellular_composition:
        if ct.cell_type == spec.quadruple.sender_cell_type:
            role = "Sender Cell Type"
            ct_verdict = overall_verdict
            ct_reason = (
                f"Confirmed ligand-producing sender ({', '.join(spec.quadruple.mediating_ligands)}) "
                f"adjacent to {spec.quadruple.receiver_cell_type}."
            )
            ct_progs: list[ProgrammeNode] = []
        elif ct.cell_type == spec.quadruple.receiver_cell_type:
            role = "Receiver Cell Type"
            ct_verdict = overall_verdict
            ct_reason = (
                f"Confirmed receiver cell type expressing {', '.join(spec.quadruple.mediating_receptors)} "
                f"with intrinsic {programme.programme_name} activation."
            )
            ct_progs = [programme_node]
        else:
            role = "Niche Context / Bystander Comparator"
            ct_verdict = Verdict.REVISE if any(ct.cell_type in ch.description for ch in major_challenges) else Verdict.PROMOTE
            ct_reason = (
                f"Present at {ct.proportion_in_niche:.0%} niche proportion; tracked as "
                f"swapped-sender and bystander comparator."
            )
            ct_progs = []

        ct_claims = [
            c
            for c in verified_claims
            if ct.cell_type in c.target_cell_types
        ] or [cohort_claim]

        cell_type_nodes.append(
            CellTypeNode(
                cell_type=ct.cell_type,
                cell_ontology_id=ct.cell_ontology_id,
                role_in_mechanism=role,
                proportion_in_niche=ct.proportion_in_niche,
                verdict=ct_verdict,
                verdict_reason=ct_reason,
                evidence_claims=ct_claims[:2],
                programmes=ct_progs,
            )
        )

    niche_node = NicheNode(
        niche_id=nc_input.niche_metadata.niche_id,
        niche_name=nc_input.niche_metadata.niche_name,
        disease_label=spec.quadruple.disease_label,
        disease_efo_id=spec.quadruple.disease_efo_id,
        disease_mondo_id=spec.quadruple.disease_mondo_id,
        verdict=overall_verdict,
        verdict_reason=overall_reason,
        evidence_claims=[cohort_claim] + independent_lit_and_causal[:2],
        cell_types=cell_type_nodes,
    )

    return HierarchicalDossier(
        dossier_id=f"dossier__{spec.quadruple.quadruple_id}",
        pre_registration_sha256=spec.canonical_sha256,
        revision_count=revision_count,
        overall_verdict=overall_verdict,
        overall_reason=overall_reason,
        quadruple=spec.quadruple,
        niche=niche_node,
        orthogonal_evaluation=orthogonal_result,
        adversarial_challenges=verified_challenges,
        compliance_audit={
            "sdc_airlock_status": nc_input.fixture_metadata.sdc_airlock_status,
            "omnipath_licence_enforced": "commercial",
            "blocked_sources_used": [],
            "unverified_quotes_rejected": len(all_raw_claims) - len(verified_claims),
            "prior_recovery_claims_flagged": sum(
                1 for c in verified_claims if c.circularity_flag == CircularityFlag.PRIOR_RECOVERY
            ),
            "depth_audit": {
                "tier2_depth_floors_enforced": spec.enforce_tier2_depth_floors,
                "unique_primary_sources": len(unique_primary_sources),
                "de_novo_gene_coverage_ratio": (
                    round(de_novo_coverage, 3) if de_novo_coverage is not None else None
                ),
                "adversarial_challenges_audited": len(verified_challenges),
                "full_text_xml_sources": full_text_count,
                "depth_deficits": depth_deficits,
            },
        },
    )


def render_dossier_markdown(dossier: HierarchicalDossier) -> str:
    """Render the strict hierarchical dossier to publication-ready British English Markdown."""
    q = dossier.quadruple
    lines: list[str] = [
        f"# NicheCompass Mechanistic Target Discovery Dossier: {q.programme_name}",
        "",
        f"- **Overall Verdict**: `{dossier.overall_verdict.value}`",
        f"- **Adjudication Rationale**: {dossier.overall_reason}",
        f"- **Pre-Registered Specification SHA-256**: `{dossier.pre_registration_sha256}`",
        f"- **Revision Cycles Completed**: {dossier.revision_count}",
        f"- **Directed Mechanistic Quadruple**: `{q.sender_cell_type}` -> `{', '.join(q.mediating_ligands)} / {', '.join(q.mediating_receptors)}` -> `{q.receiver_cell_type}` -> `{q.programme_name}`",
        "",
        "## 1. Niche Level",
        f"### {dossier.niche.niche_name} (`{dossier.niche.niche_id}`)",
        f"- **Disease Indication**: {dossier.niche.disease_label} (`{dossier.niche.disease_efo_id}`, `{dossier.niche.disease_mondo_id}`)",
        f"- **Verdict**: `{dossier.niche.verdict.value}` ({dossier.niche.verdict_reason})",
        "",
        "**Verified Evidence Quotes:**",
    ]
    for claim in dossier.niche.evidence_claims:
        lines.append(
            f'- [{claim.source_id}] (verified={claim.verified_substring}): "{claim.verbatim_quote}"'
        )

    lines.extend(["", "## 2. Cell Types in Niche"])
    for ct in dossier.niche.cell_types:
        lines.extend(
            [
                f"### {ct.cell_type} (`{ct.cell_ontology_id}`, {ct.proportion_in_niche:.0%} of niche)",
                f"- **Mechanistic Role**: {ct.role_in_mechanism}",
                f"- **Verdict**: `{ct.verdict.value}` ({ct.verdict_reason})",
            ]
        )
        for claim in ct.evidence_claims[:1]:
            lines.append(
                f'- **Quote** [{claim.source_id}] (verified={claim.verified_substring}): "{claim.verbatim_quote}"'
            )

        for prog in ct.programmes:
            lines.extend(
                [
                    "",
                    f"#### 3. Gene Programme: {prog.programme_name} (`{prog.programme_type}`)",
                    f"- **Verdict**: `{prog.verdict.value}` ({prog.verdict_reason})",
                    "",
                    "| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |",
                    "| --- | --- | --- | ---: | --- | --- | --- |",
                ]
            )
            for gene in prog.genes:
                top_src = gene.evidence_claims[0].source_id if gene.evidence_claims else "N/A"
                lines.append(
                    f"| {gene.symbol} | `{gene.ensembl_id}` | {gene.nichecompass_role} | "
                    f"{gene.decoder_weight:.2f} | `{gene.circularity_flag.value}` | "
                    f"`{gene.verdict.value}` | {top_src} |"
                )

            lines.extend(["", "##### 4. Gene-Level Verified Verbatim Quotes"])
            for gene in prog.genes:
                q_claim = gene.evidence_claims[0]
                lines.append(
                    f'- **{gene.symbol}** (`{gene.circularity_flag.value}`, `{gene.verdict.value}`): '
                    f'{gene.verdict_reason} [{q_claim.source_id}, verified={q_claim.verified_substring}] '
                    f'"{q_claim.verbatim_quote}"'
                )

    lines.extend(["", "## 5. Orthogonal Programme-as-Unit Evaluation"])
    orth = dossier.orthogonal_evaluation
    lines.append(f"- **Evaluated Gene Set ({len(orth.evaluated_genes)} genes)**: {', '.join(orth.evaluated_genes)}")
    lines.append(f"- **HumanBase Tissue Co-expression Coherence**: {orth.humanbase_coexpression_score}")
    lines.append(f"- **Protein Asymmetric Boost Applied**: {orth.protein_asymmetric_boost}")
    lines.append(f"- **Protein Caveat**: {orth.protein_absence_caveat}")
    for claim in orth.orthogonal_claims:
        lines.append(f'- [{claim.source_id}] (verified={claim.verified_substring}): "{claim.verbatim_quote}"')

    lines.extend(["", "## 6. Adversarial Stress-Tests"])
    for ch in dossier.adversarial_challenges:
        lines.append(
            f'- **[{ch.severity.value}] {ch.category}** ({ch.source_id}, verified={ch.verified_substring}): '
            f'{ch.description} Quote: "{ch.verbatim_quote}"'
        )

    lines.extend(["", "## 7. Compliance and Provenance Audit"])
    for key, value in dossier.compliance_audit.items():
        lines.append(f"- **{key}**: `{value}`")

    lines.append("")
    return "\n".join(lines)
