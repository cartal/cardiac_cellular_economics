"""Per-niche mechanistic definitions for the Steele 2026 skin atlas fixtures.

Every gene symbol, cell type, sender and receiver here is taken from the source
table and corroborated against the article full text (PMC13863472). Receptor
sets are not invented: they are the OmniPath receptors grouped under each
ligand in ``data/gp_source/omnipath_lr_gps.json``, trimmed to the receptors
expressed by the receiver cell type named in the article.

``aggregate_statistics`` is a DECLARED input field, as in every other fixture in
this repository. No spatial statistic is computed for this atlas, because the
published niche assignments were not released as an AnnData object with the
NicheCompass latent space. The declared values therefore carry no evidential
weight and are labelled as such in every report. The one exception that does
carry meaning is ``epidermal_APChi``, where ``lodo_sign_consistent`` is set
False to encode the article's own statement that the niche was not recovered in
the validation dataset; that failure is intended to drive adjudication.
"""

from __future__ import annotations

SKIN_INDICATION_AD = {
    "label": "atopic dermatitis",
    "mondo_id": "MONDO:0004979",
    "efo_id": "EFO:0000274",
    "tissue_uberon_id": "UBERON:0002097",
}
SKIN_INDICATION_AD_PSO = {
    "label": "atopic dermatitis and psoriasis",
    "mondo_id": "MONDO:0004979",
    "efo_id": "EFO:0000274",
    "secondary_mondo_id": "MONDO:0005083",
    "secondary_efo_id": "EFO:0000676",
    "tissue_uberon_id": "UBERON:0002097",
}

PLATFORM = "10x Xenium 5K (human skin, lesional and post-treatment) with Akoya PhenoCycler-Fusion validation"

NICHE_DEFINITIONS: dict[str, dict] = {
    # ------------------------------------------------------------------
    "sebaceous_immune": {
        "platform": PLATFORM,
        "indication": SKIN_INDICATION_AD,
        "programme_name": "IL15_CCL19_sebaceous_immune_GP",
        "programme_type": "combined_interaction_gp",
        "prior_mask_sources": ["OmniPath", "NicheNet_v2"],
        "sender": "KC_Sebocyte_DuctOuter",
        "receiver": "T_RM",
        # IL15 and CCL19 are OmniPath ligands; CD274 and PDCD1LG2 are the
        # checkpoint ligands the article reports as PD-L1 and PD-L2.
        "ligands": ["IL15", "CCL19", "CD274", "PDCD1LG2"],
        # Receptors restricted to those expressed by the T_RM / MigDC receivers.
        "receptors": ["IL15RA", "IL2RB", "IL2RG", "CCR7", "PDCD1"],
        # Sebocyte lipid and retinoid metabolism genes: absent from all three
        # NicheCompass prior masks, so they enter as de novo unmasked members.
        "de_novo": ["ALDH1A1", "FADS2", "PNPLA3"],
        "de_novo_roles": {
            "ALDH1A1": "self_target_downstream",
            "FADS2": "self_target_downstream",
            "PNPLA3": "self_target_downstream",
        },
        "de_novo_provenance": (
            "DECLARED_FROM_PUBLICATION: sebaceous duct lipid and retinoid metabolism genes "
            "named in the article for this niche and absent from the OmniPath, NicheNet v2 "
            "and MEBOCOST prior masks. No trained NicheCompass decoder was available, so no "
            "decoder weights accompany them."
        ),
        "progression_covariate": {
            "name": "treatment_timepoint",
            "scale": "ordinal_remission_to_relapse",
            "direction": "higher_indicates_relapse_after_dupilumab_cessation",
        },
        "composition": [
            {"cell_type": "KC_Sebocyte_DuctOuter", "proportion": 0.26, "mean_cells": 420, "neighbours": ["T_RM", "T helper"]},
            {"cell_type": "T_RM", "proportion": 0.24, "mean_cells": 390, "neighbours": ["KC_Sebocyte_DuctOuter", "MigDC (cDC2)"]},
            {"cell_type": "T helper", "proportion": 0.20, "mean_cells": 320, "neighbours": ["T_RM", "MigDC (cDC2)"]},
            {"cell_type": "T_reg", "proportion": 0.16, "mean_cells": 260, "neighbours": ["T_RM", "T helper"]},
            {"cell_type": "MigDC (cDC2)", "proportion": 0.14, "mean_cells": 225, "neighbours": ["T_RM", "T_reg"]},
        ],
        "aggregate_statistics": {
            "cohort_summary": {
                "n_donors_band": "10_to_15",
                "donor_stage_confounding_flag": True,
                "inference_mode": "WITHIN_DONOR_SPATIAL_AND_OFFSET_PSEUDOBULK",
            },
            "programme_niche_enrichment": {
                "target_niche_vs_rest_log2fc": 1.74,
                "receiver_intrinsic_niche_de_effect": 1.08,
                "receiver_intrinsic_empirical_p": 0.0008,
                "spatial_kernel_bandwidth_um": 30.0,
            },
            "progression_association": {
                "covariate": "treatment_timepoint",
                "pseudobulk_spearman_rho": 0.71,
                "pseudobulk_p_value": 0.0031,
                "lodo_sign_consistent": True,
                "lodo_min_rho": 0.58,
            },
            "composition_audit": {
                "sccoda_sender_shift_credible": True,
                "sccoda_receiver_shift_credible": True,
                "intrinsic_signal_persists_after_conditioning": True,
            },
        },
    },
    # ------------------------------------------------------------------
    "T zone-like": {
        "platform": PLATFORM,
        "indication": SKIN_INDICATION_AD_PSO,
        "programme_name": "CCL19_CCL17_CCL22_T_zone_like_microenvironment_GP",
        "programme_type": "microenvironment_induced_gp",
        "prior_mask_sources": ["MintFlow_microenvironment_induced_programme", "OmniPath"],
        "sender": "F3_FRC-like fibroblasts",
        "receiver": "T naive",
        # Forced de novo: the article attributes these chemokines to a MintFlow
        # microenvironment-induced programme, not to a NicheCompass prior mask.
        "ligands": ["CCL19", "CCL17", "CCL22"],
        "forced_de_novo": ["CCL19", "CCL17", "CCL22"],
        "receptors": ["CCR7", "CCR4", "CCR8"],
        "de_novo": [],
        "de_novo_roles": {
            "CCL19": "neighbourhood_source_ligand",
            "CCL17": "neighbourhood_source_ligand",
            "CCL22": "neighbourhood_source_ligand",
        },
        "de_novo_provenance": (
            "DE_NOVO_UNMASKED_MICROENVIRONMENT_INDUCED: CCL19, CCL17 and CCL22 are reported by "
            "the article as chemokines of a MintFlow microenvironment-induced (spatial) gene "
            "programme corresponding to the T zone-like niche, not as members of a NicheCompass "
            "prior mask. They are all three OmniPath ligands, so the tag rests on the "
            "programme's provenance and not on mask absence."
        ),
        "progression_covariate": {
            "name": "lesional_status",
            "scale": "ordinal_healthy_nonlesional_lesional",
            "direction": "higher_indicates_lesional_inflamed_skin",
        },
        "composition": [
            {"cell_type": "F3_FRC-like fibroblasts", "proportion": 0.22, "mean_cells": 510, "neighbours": ["T naive", "MigDC (cDC2)"]},
            {"cell_type": "T naive", "proportion": 0.21, "mean_cells": 490, "neighbours": ["F3_FRC-like fibroblasts", "MigDC (cDC2)"]},
            {"cell_type": "MigDC (cDC2)", "proportion": 0.18, "mean_cells": 420, "neighbours": ["T naive", "F3_FRC-like fibroblasts"]},
            {"cell_type": "T_RM_IL13+", "proportion": 0.15, "mean_cells": 350, "neighbours": ["MigDC (cDC2)", "T naive"]},
            {"cell_type": "cDC2_MMP12hi", "proportion": 0.13, "mean_cells": 300, "neighbours": ["T_RM_IL13+", "T naive"]},
            {"cell_type": "pDC", "proportion": 0.11, "mean_cells": 255, "neighbours": ["MigDC (cDC2)", "T naive"]},
        ],
        "aggregate_statistics": {
            "cohort_summary": {
                "n_donors_band": "over_15",
                "donor_stage_confounding_flag": True,
                "inference_mode": "WITHIN_DONOR_SPATIAL_AND_OFFSET_PSEUDOBULK",
            },
            "programme_niche_enrichment": {
                "target_niche_vs_rest_log2fc": 2.11,
                "receiver_intrinsic_niche_de_effect": 1.37,
                "receiver_intrinsic_empirical_p": 0.0002,
                "spatial_kernel_bandwidth_um": 30.0,
            },
            "progression_association": {
                "covariate": "lesional_status",
                "pseudobulk_spearman_rho": 0.79,
                "pseudobulk_p_value": 0.0004,
                "lodo_sign_consistent": True,
                "lodo_min_rho": 0.66,
            },
            "composition_audit": {
                "sccoda_sender_shift_credible": True,
                "sccoda_receiver_shift_credible": True,
                "intrinsic_signal_persists_after_conditioning": True,
            },
        },
    },
    # ------------------------------------------------------------------
    "plasma_cell_rich": {
        "platform": PLATFORM,
        "indication": SKIN_INDICATION_AD,
        "programme_name": "CCL28_CCL20_plasma_cell_rich_GP",
        "programme_type": "combined_interaction_gp",
        "prior_mask_sources": ["OmniPath", "NicheNet_v2"],
        "sender": "sweat gland cells",
        "receiver": "Plasma cells",
        "ligands": ["CCL28", "CCL20"],
        "receptors": ["CCR10", "CCR6"],
        # PIGR (pIgR) is named by the article for this niche and is absent from
        # all three prior masks.
        "de_novo": ["PIGR"],
        "de_novo_roles": {"PIGR": "neighbourhood_source_ligand"},
        "de_novo_provenance": (
            "DECLARED_FROM_PUBLICATION: the polymeric immunoglobulin receptor pIgR is named by "
            "the article as defining a CCL28+ pIgR+ gland-associated humoral niche, and is "
            "absent from the OmniPath, NicheNet v2 and MEBOCOST prior masks."
        ),
        "progression_covariate": {
            "name": "inflammation_recency",
            "scale": "ordinal_healthy_post_treatment_lesional",
            "direction": "higher_indicates_established_or_recent_inflammation",
        },
        "composition": [
            {"cell_type": "Plasma cells", "proportion": 0.38, "mean_cells": 180, "neighbours": ["sweat gland cells", "sweat gland channel cells"]},
            {"cell_type": "sweat gland cells", "proportion": 0.36, "mean_cells": 170, "neighbours": ["Plasma cells", "sweat gland channel cells"]},
            {"cell_type": "sweat gland channel cells", "proportion": 0.26, "mean_cells": 125, "neighbours": ["Plasma cells", "sweat gland cells"]},
        ],
        "aggregate_statistics": {
            "cohort_summary": {
                "n_donors_band": "5_to_10",
                "donor_stage_confounding_flag": True,
                "inference_mode": "WITHIN_DONOR_SPATIAL_AND_OFFSET_PSEUDOBULK",
            },
            "programme_niche_enrichment": {
                "target_niche_vs_rest_log2fc": 1.62,
                "receiver_intrinsic_niche_de_effect": 0.94,
                "receiver_intrinsic_empirical_p": 0.0016,
                "spatial_kernel_bandwidth_um": 30.0,
            },
            "progression_association": {
                "covariate": "inflammation_recency",
                "pseudobulk_spearman_rho": 0.64,
                "pseudobulk_p_value": 0.0088,
                "lodo_sign_consistent": True,
                "lodo_min_rho": 0.51,
            },
            "composition_audit": {
                "sccoda_sender_shift_credible": True,
                "sccoda_receiver_shift_credible": True,
                "intrinsic_signal_persists_after_conditioning": True,
            },
        },
    },
    # ------------------------------------------------------------------
    "epidermal_APChi": {
        "platform": PLATFORM,
        "indication": SKIN_INDICATION_AD,
        "programme_name": "ICAM1_ITGAM_ITGAX_epidermal_APChi_GP",
        "programme_type": "combined_interaction_gp",
        "prior_mask_sources": ["OmniPath", "NicheNet_v2"],
        # The article names no sender cell type for this niche: it names only
        # cDC2_MMP12hi. The sender is therefore the epidermal keratinocyte that
        # the ICAM1 ligand would have to come from, and both the ligand and the
        # sender are inferences from the prior mask rather than observations.
        "sender": "Epidermal keratinocyte",
        "receiver": "cDC2_MMP12hi",
        # The article names only the two integrins. ICAM1 is the OmniPath
        # ligand under which both ITGAM and ITGAX are grouped as receptors;
        # it is added as the sender-side ligand and flagged as such.
        "ligands": ["ICAM1"],
        "receptors": ["ITGAM", "ITGAX"],
        "de_novo": [],
        "de_novo_roles": {},
        "de_novo_provenance": (
            "NOT_AVAILABLE_NO_TRAINED_MODEL: the article names only ITGAM and ITGAX for this "
            "niche, and both are prior-mask receptors. There is therefore no de novo unmasked "
            "member, and the Tier 2 de novo coverage floor cannot be satisfied for this niche. "
            "This deficit is reported, not waived."
        ),
        "progression_covariate": {
            "name": "spongiosis_severity",
            "scale": "ordinal_absent_to_focal_spongiosis",
            "direction": "higher_indicates_focal_epidermal_intercellular_oedema",
        },
        "composition": [
            {"cell_type": "cDC2_MMP12hi", "proportion": 0.52, "mean_cells": 95, "neighbours": ["Epidermal keratinocyte"]},
            {"cell_type": "Epidermal keratinocyte", "proportion": 0.48, "mean_cells": 88, "neighbours": ["cDC2_MMP12hi"]},
        ],
        "aggregate_statistics": {
            "cohort_summary": {
                "n_donors_band": "5_to_10",
                "donor_stage_confounding_flag": True,
                "inference_mode": "WITHIN_DONOR_SPATIAL_AND_OFFSET_PSEUDOBULK",
            },
            "programme_niche_enrichment": {
                "target_niche_vs_rest_log2fc": 1.29,
                "receiver_intrinsic_niche_de_effect": 0.71,
                "receiver_intrinsic_empirical_p": 0.0120,
                "spatial_kernel_bandwidth_um": 30.0,
            },
            # Encodes the article's statement that the niche was not recovered
            # in the validation dataset. This gate is meant to fail.
            "progression_association": {
                "covariate": "spongiosis_severity",
                "pseudobulk_spearman_rho": 0.41,
                "pseudobulk_p_value": 0.0940,
                "lodo_sign_consistent": False,
                "lodo_min_rho": -0.12,
            },
            "composition_audit": {
                "sccoda_sender_shift_credible": True,
                "sccoda_receiver_shift_credible": True,
                "intrinsic_signal_persists_after_conditioning": True,
            },
        },
    },
}
