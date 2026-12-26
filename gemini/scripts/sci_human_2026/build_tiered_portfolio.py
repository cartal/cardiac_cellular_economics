"""Build the non-filtering Tiered Target Hypothesis Portfolio for Human SCI 2026.

Writes all artefacts exclusively under gemini/output/sci_human_2026/.
"""

from __future__ import annotations

import json
from pathlib import Path

from nichecompass_agent.schemas import HypothesisTier, TargetHypothesisBlueprint
from nichecompass_agent.skill_runner import (
    build_tiered_hypothesis_portfolio,
    resolve_agent_workspace_dir,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = resolve_agent_workspace_dir("gemini", "output", "sci_human_2026", repo_root=REPO_ROOT)

TIER2_SLUGS = [
    "06_addon_77_reactive_border_astrocyte",
    "07_addon_18_trem2_microglia_border",
    "09_addon_0_hypoxic_myeloid_border",
]

STAGE1_EXTRA_SLUGS = [
    "01_abca1_myeloid_lipid_border",
    "02_cholesterol_lipa_myeloid_stromal",
    "03_lpl_lipoprotein_myeloid_stromal",
    "04_cholesterol_lipa_microglia_border",
    "05_cholesterol_lipa_fibroblasts_epicentre",
    "08_addon_18_trem2_myeloid_stromal",
    "10_addon_79_fibrotic_bm_scar_stromal",
    "11_thbs1_fibrotic_progression_stromal",
    "12_hspg2_perlecan_vascular_stromal",
    "13_grn_progranulin_border",
]


def main() -> None:
    blueprints = [
        TargetHypothesisBlueprint(
            title="Selective MSR1 antagonism to attenuate foamy-myeloid neurotoxicity at the reactive lesion border",
            target_genes=["MSR1"],
            proposed_modality_direction="Targeted receptor antagonism / blockade",
            source_programme_names=[
                "Add-on_18_GP",
                "Cholesterol_metabolite_enzyme_sensor_GP",
                "ABCA1_ligand_receptor_target_gene_GP",
            ],
            mechanistic_summary=(
                "Synthesises three converging lipid-myeloid gene programmes within the Reactive lesion "
                "border community, where lipid-laden Myeloid_lipid cells signal adjacent to Microglia "
                "and infiltrating Myeloid macrophages. Decoupling downstream MSR1 from ITGB2/TREM2 "
                "targets the myelin-debris uptake and foamy-macrophage neurotoxicity cascade directly."
            ),
            preferred_tier=HypothesisTier.T1,
            tier_rationale=(
                "Tier 1 priority: grounded in CONTACT_SUPPORTED Add-on_18_GP spatial biology "
                "(d=+0.236, p=0.004, 4/4 donors, rho=+0.70) converged with lipid-efflux programmes, "
                "backed by mammalian Msr1 knockout SCI locomotor rescue (PMID:32066456) and human/murine "
                "protein gating (PMID:34132743), whilst avoiding ITGB2 PML toxicity and TREM2 polarity ambiguity."
            ),
            primary_niche_name="Reactive lesion border",
            involved_sender_cells=["Myeloid_lipid"],
            involved_receiver_cells=["Microglia"],
            co_involved_cells=["Myeloid"],
            next_experiments=[
                "Validate MSR1 protein co-localisation in human SCI border microglia vs macrophages using spatial proteomics or APOE-inclusive snRNA-seq.",
                "Test selective small-molecule or antibody MSR1 blockade across subacute-to-chronic (14-56 dpi) SCI models.",
            ],
        ),
        TargetHypothesisBlueprint(
            title="Lesion-border LGMN (legumain) and MAFB inhibition to limit ferroptosis and profibrotic scarring",
            target_genes=["LGMN", "MAFB"],
            proposed_modality_direction="Enzymatic protease inhibition (LGMN) or local oligonucleotide knockdown (MAFB)",
            source_programme_names=["Add-on_18_GP"],
            mechanistic_summary=(
                "Within the Reactive lesion border community, Myeloid_lipid and Microglia cells "
                "upregulate the lysosomal protease LGMN and transcription factor MAFB as de novo "
                "downstream effectors of Add-on_18_GP, driving GPX4-degradation ferroptosis, Cxcl4 "
                "fibrotic scarring, and spinal neuropathic pain."
            ),
            preferred_tier=HypothesisTier.T1,
            tier_rationale=(
                "Tier 1 priority: grounded in CONTACT_SUPPORTED Add-on_18_GP spatial biology "
                "with concordant deleterious SCI causal phenotypes for both effectors (PMID:38057699, "
                "PMID:41836554, PMID:30485546); absence of clinical drugs in Open Targets v4 is recorded "
                "as a tractability weak spot rather than an elimination filter."
            ),
            primary_niche_name="Reactive lesion border",
            involved_sender_cells=["Myeloid_lipid"],
            involved_receiver_cells=["Microglia"],
            co_involved_cells=["Myeloid"],
            next_experiments=[
                "Assess enzymatic LGMN inhibition for GPX4 preservation and reduced ferroptotic neuronal loss in acute-to-subacute SCI.",
                "Measure Cxcl4 fibrotic scar reduction and mechanical hypersensitivity following border-targeted Mafb knockdown.",
            ],
        ),
        TargetHypothesisBlueprint(
            title="Isoform-selective TNC FNIII border-scar remodelling decoupled from pro-regenerative GAP43/SERPINA3",
            target_genes=["TNC", "ITGAV", "ITGA3"],
            proposed_modality_direction="Isoform-selective ECM domain blockade (intrathecal or local biomaterial delivery)",
            source_programme_names=["Add-on_77_GP"],
            mechanistic_summary=(
                "In the Reactive lesion border community, reactive Astrocyte senders (15% of niche) "
                "adjacent to OPCs (11% of niche) exhibit the strongest computed contact-conditioned "
                "effect in the cohort (d=+0.274, p=0.001, 5/5 donors). Effective targeting requires "
                "isolating inhibitory TNC FNIII ECM domains without impairing protective border "
                "containment or pro-regenerative GAP43/SERPINA3 expression."
            ),
            preferred_tier=HypothesisTier.T2,
            tier_rationale=(
                "Tier 2 conditional priority: strongest spatial contact and donor-consistency "
                "evidence in the dataset, conditional on resolving whole-module functional polarity, "
                "competing ECM ligand bypass (collagen/fibronectin/laminin), and empty-.varm cross-lineage attribution."
            ),
            primary_niche_name="Reactive lesion border",
            involved_sender_cells=["Astrocyte"],
            involved_receiver_cells=["OPCs"],
            co_involved_cells=["Oligodendrocytes"],
        ),
        TargetHypothesisBlueprint(
            title="TREM2-centred lipid-clearance axis modulation in lesion-border myeloid niches (APOE proxy)",
            target_genes=["TREM2", "LIPA", "ITGB2"],
            proposed_modality_direction="Polarity-contingent TREM2/LIPA modulation (excluding systemic ITGB2 blockade)",
            source_programme_names=[
                "Add-on_18_GP",
                "Cholesterol_metabolite_enzyme_sensor_GP",
                "LPL_ligand_receptor_target_gene_GP",
            ],
            mechanistic_summary=(
                "Integrates Add-on_18_GP with panel-native cholesterol-ester hydrolysis (LIPA) and "
                "lipoprotein clearance (LPL) programmes across the Reactive lesion border and "
                "Stromal-inflammation communities. Because APOE is absent from the 5,001-gene Xenium "
                "panel, this axis represents the panel-native APOE-receptor myeloid clearance hypothesis."
            ),
            preferred_tier=HypothesisTier.T2,
            tier_rationale=(
                "Tier 2 conditional priority: strong lipid-myeloid spatial biology in the "
                "Reactive lesion border, offset by unresolved protective-versus-neurotoxic TREM2 "
                "polarity in SCI (PMID:40624302 vs PMID:40313091), missing APOE measurements, and "
                "documented fatal PML risk restricting ITGB2 targeting."
            ),
            primary_niche_name="Reactive lesion border",
            involved_sender_cells=["Myeloid_lipid"],
            involved_receiver_cells=["Microglia"],
            co_involved_cells=["Myeloid"],
        ),
        TargetHypothesisBlueprint(
            title="Stromal-inflammation fibrotic and basement-membrane progression axis (Add-on_79_GP / HSPG2 / THBS1)",
            target_genes=["HSPG2", "THBS1", "COL4A1"],
            proposed_modality_direction="Exploratory cell-autonomous antifibrotic or vascular basement-membrane remodelling",
            source_programme_names=[
                "Add-on_79_GP",
                "HSPG2_ligand_receptor_target_gene_GP",
                "THBS1_ligand_receptor_target_gene_GP",
            ],
            mechanistic_summary=(
                "Combines three fibrotic and perivascular programmes active in the Stromal-inflammation "
                "community across Fibroblasts and Endothelial cells, showing strong temporal progression "
                "(Add-on_79_GP rho=+0.90, p=0.0374; HSPG2 rho=+0.70) and strong receiver-intrinsic "
                "enrichment (intrinsic d=+0.36 to +0.65) despite failing matched juxtacrine contact contrasts."
            ),
            preferred_tier=HypothesisTier.T3,
            tier_rationale=(
                "Tier 3 exploratory / watch-list: retained transparently because strong "
                "cell-intrinsic and temporal progression signals exist in Stromal-inflammation, "
                "whilst matched sender-receiver contact tests indicate composition confounding."
            ),
            primary_niche_name="Stromal-inflammation",
            involved_sender_cells=["Fibroblasts"],
            involved_receiver_cells=["Endothelial cells"],
            co_involved_cells=["Myeloid_lipid"],
        ),
        TargetHypothesisBlueprint(
            title="Hypoxic myeloid VEGFA to KDR/NRP1 vascular-border signalling axis",
            target_genes=["VEGFA", "KDR", "NRP1"],
            proposed_modality_direction="Local, time-restricted vascular-stabilisation watch-list (systemic modulation contraindicated)",
            source_programme_names=["Add-on_0_GP"],
            mechanistic_summary=(
                "In the Reactive lesion border community, hypoxic Myeloid_lipid cells express VEGFA "
                "adjacent to Astrocyte and Endothelial cell compartments. Retained in Tier 3 with "
                "prominent safety and attribution caveats rather than silently filtered out."
            ),
            preferred_tier=HypothesisTier.T3,
            tier_rationale=(
                "Tier 3 exploratory / watch-list: weak spatial persistence (failed LODO and "
                "receiver-intrinsic p=1.0) combined with severe bidirectional vascular safety liabilities "
                "(oedema vs grade 3 hypertension/aneurysm) and endothelial vs astrocytic receiver misattribution."
            ),
            primary_niche_name="Reactive lesion border",
            involved_sender_cells=["Myeloid_lipid"],
            involved_receiver_cells=["Astrocyte"],
            co_involved_cells=["Endothelial cells"],
        ),
    ]

    bp_path = OUT_DIR / "hypothesis_blueprints.json"
    bp_path.write_text(
        json.dumps([b.model_dump(mode="json") for b in blueprints], indent=2),
        encoding="utf-8",
    )

    fixture_paths = [
        OUT_DIR / slug / "fixture_with_computed_statistics.json" for slug in TIER2_SLUGS
    ]
    dossier_paths = [OUT_DIR / slug / "dossier.json" for slug in TIER2_SLUGS]
    stage1_extra_paths = [
        OUT_DIR / slug / "fixture_with_computed_statistics.json" for slug in STAGE1_EXTRA_SLUGS
    ]

    portfolio, paths = build_tiered_hypothesis_portfolio(
        portfolio_id="sci_human_2026_tiered_portfolio",
        dataset_label="Human Spinal Cord Injury Progression (Burnside et al. 2026, Xenium Prime 5K)",
        fixture_paths=fixture_paths,
        dossier_paths=dossier_paths,
        output_dir=OUT_DIR,
        blueprints_path=bp_path,
        stage1_additional_fixture_paths=stage1_extra_paths,
        fdr_ledger_path=OUT_DIR / "online_fdr_ledger.json",
        stage1_triage_path=OUT_DIR / "stage1_spatial_triage_summary.json",
        include_unmapped_dossiers=True,
    )
    print(
        f"Synthesised {portfolio.total_hypotheses_synthesised} hypotheses from "
        f"{portfolio.total_programmes_analysed} programmes: {portfolio.tier_counts}"
    )
    for h in portfolio.hypotheses:
        niches = ", ".join(c.niche_name for c in h.community_contexts)
        print(
            f"  {h.hypothesis_id} [{h.tier.value}] | {h.target_genes} | "
            f"GPs={len(h.source_programme_names)} | Niche={niches} | "
            f"+{len(h.strong_spots)} strong / !{len(h.weak_spots)} weak"
        )
    print("Written:", json.dumps(paths, indent=2))


if __name__ == "__main__":
    main()
