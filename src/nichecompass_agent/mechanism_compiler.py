"""Candidate mechanism compilation and SHA-256 pre-registration sealing.

Translates a NicheCompass gene programme and niche composition into a typed
DirectedMechanismQuadruple and seals a canonical PreRegisteredTestSpec SHA-256
digest prior to any external search or adjudication.
"""

from __future__ import annotations

from nichecompass_agent.schemas import (
    DirectedMechanismQuadruple,
    NicheCompassGeneProgramme,
    NicheCompassInput,
    PreRegisteredTestSpec,
)


def compile_quadruple(
    nc_input: NicheCompassInput,
    programme_index: int = 0,
    revision_number: int = 0,
    revision_notes: str = "",
    sender_override: str | None = None,
    receiver_override: str | None = None,
) -> DirectedMechanismQuadruple:
    """Compile a NicheCompass gene programme into a DirectedMechanismQuadruple."""
    if not nc_input.gene_programmes:
        raise ValueError("NicheCompassInput contains no gene programmes to compile.")

    programme: NicheCompassGeneProgramme = nc_input.gene_programmes[programme_index]
    indication = nc_input.niche_metadata.disease_indication

    # A de novo add-on gene can itself be the sender-side ligand, as happens
    # when the programme is microenvironment-induced rather than taken from a
    # prior interaction mask. Such a gene mediates the mechanism and must enter
    # the quadruple as a ligand; it stays in de_novo_addon_genes, so the de novo
    # coverage floor still applies to it.
    ligands = [
        g.symbol
        for g in programme.prior_masked_genes + programme.de_novo_addon_genes
        if "ligand" in g.nichecompass_role or "source" in g.nichecompass_role
    ]
    receptors = [
        g.symbol
        for g in programme.prior_masked_genes
        if "receptor" in g.nichecompass_role
    ]
    prior_targets = [
        g.symbol
        for g in programme.prior_masked_genes
        if ("downstream" in g.nichecompass_role or "target" in g.nichecompass_role)
        and "receptor" not in g.nichecompass_role
    ]
    de_novo_targets = [g.symbol for g in programme.de_novo_addon_genes]

    disease_label = (
        nc_input.normalised_efo.label
        if nc_input.normalised_efo is not None
        else indication.label
    )

    quadruple_id = (
        f"{nc_input.niche_metadata.niche_id}__{programme.programme_name}__rev{revision_number}"
    )

    return DirectedMechanismQuadruple(
        quadruple_id=quadruple_id,
        niche_name=nc_input.niche_metadata.niche_name,
        programme_name=programme.programme_name,
        sender_cell_type=sender_override or programme.candidate_sender_cell_type,
        mediating_ligands=ligands,
        mediating_receptors=receptors,
        receiver_cell_type=receiver_override or programme.candidate_receiver_cell_type,
        downstream_prior_targets=prior_targets,
        downstream_de_novo_targets=de_novo_targets,
        disease_label=disease_label,
        disease_efo_id=indication.efo_id,
        disease_mondo_id=indication.mondo_id,
        revision_number=revision_number,
        revision_notes=revision_notes,
    )


def compile_and_seal_spec(
    nc_input: NicheCompassInput,
    programme_index: int = 0,
    revision_number: int = 0,
    revision_notes: str = "",
    sender_override: str | None = None,
    receiver_override: str | None = None,
    enforce_tier2_depth_floors: bool = True,
    require_de_novo_addon_programme: bool = True,
) -> PreRegisteredTestSpec:
    """Compile a candidate quadruple and seal an immutable SHA-256 test specification."""
    quadruple = compile_quadruple(
        nc_input=nc_input,
        programme_index=programme_index,
        revision_number=revision_number,
        revision_notes=revision_notes,
        sender_override=sender_override,
        receiver_override=receiver_override,
    )
    bandwidth = nc_input.aggregate_statistics.programme_niche_enrichment.spatial_kernel_bandwidth_um
    bandwidths = sorted({15.0, bandwidth, 50.0})

    spec = PreRegisteredTestSpec(
        quadruple=quadruple,
        niche_scope=nc_input.niche_metadata.niche_name,
        spatial_kernel_bandwidths_um=bandwidths,
        primary_estimand="receiver_intrinsic_niche_de_effect",
        min_independent_literature_claims=2,
        min_orthogonal_programme_hits=1,
        min_unique_primary_pmids=6,
        min_de_novo_gene_coverage=0.75,
        min_adversarial_challenges_audited=4,
        min_full_text_sources=1,
        enforce_tier2_depth_floors=enforce_tier2_depth_floors,
        require_de_novo_addon_programme=require_de_novo_addon_programme,
        require_verbatim_quotes=True,
        allow_prior_recovery_as_independent=False,
        critical_challenge_rejects=True,
        max_revision_cycles=2,
        online_fdr_alpha=0.05,
    )
    return spec.seal()
