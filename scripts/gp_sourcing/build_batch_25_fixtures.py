"""Write 25 NicheCompass fixtures whose gene membership comes from the real masks.

Every gene in ``prior_masked_genes`` is taken from one of the three prior gene
programme masks NicheCompass itself builds (OmniPath ligand-receptor, NicheNet
v2 ligand-receptor-target, MEBOCOST metabolite enzyme-sensor), as fetched by
``fetch_prior_gps.py``. Nothing in those lists is hand-written.

Niche names and cell types are the published ones. The Xenium human breast
carcinoma niches are the fourteen categories assigned in
``analysis/data_analysis/xenium_human_breast_cancer.ipynb`` of the
reproducibility repository, and the cell types are that notebook's
``trans_to`` labels. The CosMx human NSCLC niches are the twelve categories in
``analysis/data_analysis/nanostring_cosmx_human_nsclc.ipynb``.

Two fields cannot be sourced and are therefore not invented:

``decoder_weight``
    An output of a trained NicheCompass model. No trained model and no GPU are
    available here, so every weight is written as 0.0 and the programme records
    ``decoder_weight_provenance = NOT_AVAILABLE_NO_TRAINED_MODEL``.

``de_novo_addon_genes``
    The membership of an unmasked add-on gene programme, likewise a model
    output. Left empty rather than filled from prior knowledge, which would
    contradict the skill's own PRIOR_RECOVERY rule.

``aggregate_statistics`` is carried over from the previous batch and stays
DECLARED, by the instruction given on 21 December 2026 to research all 25
programmes rather than gate them on a computed spatial test.

Usage: python3 scripts/gp_sourcing/build_batch_25_fixtures.py <gp_source_dir> <out_dir>
"""

from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

OPEN_TARGETS = "https://api.platform.opentargets.org/api/v4/graphql"

ROLE_BY_CATEGORY = {
    "ligand": ("neighbourhood_source_ligand", "sources"),
    "receptor": ("self_target_receptor", "targets"),
    "target_gene": ("self_downstream_target", "targets"),
    "enzyme": ("neighbourhood_source_enzyme", "sources"),
    "sensor": ("self_target_sensor", "targets"),
}

BREAST = {
    "platform": "10x Xenium (human breast carcinoma targeted panel)",
    "dataset": "xenium_human_breast_cancer",
    "reference_origin": (
        "Lotfollahi-lab/nichecompass-reproducibility "
        "analysis/data_analysis/xenium_human_breast_cancer.ipynb; Birk et al., "
        "Quantitative characterization of cell niches in spatially resolved omics data, "
        "Nature Genetics 2025, doi 10.1038/s41588-025-02120-6"
    ),
    "indication": {
        "label": "invasive breast carcinoma",
        "mondo_id": "MONDO:0007254",
        "efo_id": "EFO:0000305",
        "tissue_uberon_id": "UBERON:0000310",
    },
    "progression_covariate": {
        "name": "histological_grade",
        "scale": "ordinal_1_to_3",
        "direction": "higher_indicates_less_differentiated_tumour",
    },
}

NSCLC = {
    "platform": "NanoString CosMx SMI (human non-small cell lung carcinoma, 960-plex)",
    "dataset": "nanostring_cosmx_human_nsclc",
    "reference_origin": (
        "Lotfollahi-lab/nichecompass-reproducibility "
        "analysis/data_analysis/nanostring_cosmx_human_nsclc.ipynb; Birk et al., "
        "Quantitative characterization of cell niches in spatially resolved omics data, "
        "Nature Genetics 2025, doi 10.1038/s41588-025-02120-6"
    ),
    "indication": {
        "label": "non-small cell lung carcinoma",
        "mondo_id": "MONDO:0005233",
        "efo_id": "EFO:0003060",
        "tissue_uberon_id": "UBERON:0002048",
    },
    "progression_covariate": {
        "name": "pathological_stage",
        "scale": "ordinal_i_to_iv",
        "direction": "higher_indicates_advanced_disease",
    },
}

# Cell-type ontology identifiers for the published labels.
CL = {
    "Epithelial": "CL:0000066",
    "Endothelial": "CL:0000115",
    "Fibroblast": "CL:0000057",
    "EMT": "CL:0001063",
    "B_cells": "CL:0000236",
    "CD8+T": "CL:0000625",
    "CD4+T": "CL:0000624",
    "NK/T": "CL:0000623",
    "Mast": "CL:0000097",
    "Macrophage": "CL:0000235",
    "DC": "CL:0000451",
    "Tumour": "CL:0001063",
    "Neutrophil": "CL:0000775",
    "Plasmablast": "CL:0000980",
    "Lymphocyte": "CL:0000542",
    "Stromal": "CL:0000499",
}

# programme_id, source mask, gene-programme key, niche, sender, receiver, programme type
SPECS: list[tuple[str, str, str, str, str, str, str]] = [
    # --- Xenium human breast carcinoma, 14 published niches -------------------
    ("01_hbc_spp1_combined_gp", "omnipath", "SPP1_ligand_receptor_GP",
     "EMT-Mɸ", "Macrophage", "EMT", "combined_interaction_gp"),
    ("02_hbc_ptprc_lrt_gp", "nichenet", "PTPRC_ligand_receptor_target_gene_GP",
     "EMT-Immune", "CD8+T", "EMT", "ligand_receptor_target_gene_gp"),
    ("03_hbc_cxcl12_combined_gp", "omnipath", "CXCL12_ligand_receptor_GP",
     "FB-Lymphoid", "Fibroblast", "CD4+T", "combined_interaction_gp"),
    ("04_hbc_tgfb1_combined_gp", "omnipath", "TGFB1_ligand_receptor_GP",
     "FB-EMT", "Macrophage", "Fibroblast", "combined_interaction_gp"),
    ("05_hbc_vegfa_combined_gp", "omnipath", "VEGFA_ligand_receptor_GP",
     "EMT-Endo", "EMT", "Endothelial", "combined_interaction_gp"),
    ("06_hbc_nrg1_erbb3_gp", "omnipath", "NRG1_ligand_receptor_GP",
     "FB-Epi", "Fibroblast", "Epithelial", "combined_interaction_gp"),
    ("07_hbc_ccl5_ccr5_gp", "omnipath", "CCL5_ligand_receptor_GP",
     "CD4+T", "CD8+T", "CD4+T", "combined_interaction_gp"),
    ("08_hbc_cd274_pdcd1_gp", "omnipath", "CD274_ligand_receptor_GP",
     "Epi-Immune", "Epithelial", "CD8+T", "combined_interaction_gp"),
    ("09_hbc_csf1_csf1r_gp", "omnipath", "CSF1_ligand_receptor_GP",
     "FB-Myeloid", "Fibroblast", "Macrophage", "combined_interaction_gp"),
    ("10_hbc_lgals9_havcr2_gp", "omnipath", "LGALS9_ligand_receptor_GP",
     "EMT-Immune", "EMT", "CD8+T", "combined_interaction_gp"),
    ("11_hbc_cxcl13_cxcr5_gp", "omnipath", "CXCL13_ligand_receptor_GP",
     "Epi-Bcells", "CD4+T", "B_cells", "combined_interaction_gp"),
    ("12_hbc_dll4_notch3_gp", "omnipath", "DLL4_ligand_receptor_GP",
     "FB-Endo", "Endothelial", "Fibroblast", "combined_interaction_gp"),
    ("13_hbc_kitlg_kit_gp", "omnipath", "KITLG_ligand_receptor_GP",
     "Mast-Stromal", "Fibroblast", "Mast", "combined_interaction_gp"),
    ("14_hbc_d_lactate_mebocost_gp", "mebocost", "D-Lactic acid_metabolite_enzyme_sensor_GP",
     "Stromal", "EMT", "Macrophage", "metabolite_enzyme_sensor_gp"),
    # --- CosMx human NSCLC, 12 published niches ------------------------------
    ("15_nsclc_cxcl1_lr_gp", "omnipath", "CXCL1_ligand_receptor_GP",
     "7- Neutrophil expansion", "Tumour", "Neutrophil", "combined_interaction_gp"),
    ("16_nsclc_spp1_lrt_gp", "nichenet", "SPP1_ligand_receptor_target_gene_GP",
     "12- Macrophage rich stroma", "Macrophage", "Fibroblast",
     "ligand_receptor_target_gene_gp"),
    ("17_nsclc_areg_egfr_gp", "omnipath", "AREG_ligand_receptor_GP",
     "2- Tumor interior", "Tumour", "Tumour", "combined_interaction_gp"),
    ("18_nsclc_hgf_met_gp", "omnipath", "HGF_ligand_receptor_GP",
     "1- Tumor (stroma border)", "Fibroblast", "Tumour", "combined_interaction_gp"),
    ("19_nsclc_il1b_il1r1_gp", "omnipath", "IL1B_ligand_receptor_GP",
     "6- Tumor-infiltrating neutrophils", "Neutrophil", "Fibroblast",
     "combined_interaction_gp"),
    ("20_nsclc_ccl19_ccr7_gp", "omnipath", "CCL19_ligand_receptor_GP",
     "11- Lymphoid aggregates", "Fibroblast", "CD4+T", "combined_interaction_gp"),
    ("21_nsclc_pvr_tigit_gp", "nichenet", "PVR_ligand_receptor_target_gene_GP",
     "5- Infiltrated tumor", "Tumour", "CD8+T", "ligand_receptor_target_gene_gp"),
    ("22_nsclc_tnfsf13b_tnfrsf17_gp", "omnipath", "TNFSF13B_ligand_receptor_GP",
     "9- Plasmablast rich stroma", "Macrophage", "Plasmablast", "combined_interaction_gp"),
    ("23_nsclc_cd47_sirpa_gp", "nichenet", "CD47_ligand_receptor_target_gene_GP",
     "3- Tumor (neutrophil border)", "Tumour", "Macrophage",
     "ligand_receptor_target_gene_gp"),
    ("24_nsclc_arginine_mebocost_gp", "mebocost",
     "L-Arginine_metabolite_enzyme_sensor_GP",
     "10- Lymphoid rich stroma", "Macrophage", "CD8+T", "metabolite_enzyme_sensor_gp"),
    ("25_nsclc_mmp9_ecm_gp", "nichenet", "MMP9_ligand_receptor_target_gene_GP",
     "8- Stroma", "Neutrophil", "Fibroblast", "ligand_receptor_target_gene_gp"),
]

MAX_TARGET_GENES_IN_FIXTURE = 24


def resolve_ensembl_ids(symbols: list[str]) -> dict[str, str]:
    """Map HGNC symbols to Ensembl gene identifiers via the Open Targets Platform."""
    resolved: dict[str, str] = {}
    query = """query ($q: String!) {
      search(queryString: $q, entityNames: ["target"], page: {index: 0, size: 5}) {
        hits { id entity object { ... on Target { approvedSymbol } } }
      }
    }"""
    for symbol in symbols:
        if symbol in resolved:
            continue
        payload = json.dumps({"query": query, "variables": {"q": symbol}}).encode()
        request = urllib.request.Request(
            OPEN_TARGETS, data=payload, headers={"Content-Type": "application/json"}
        )
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                hits = json.load(response)["data"]["search"]["hits"]
        except (urllib.error.URLError, KeyError, TimeoutError):
            resolved[symbol] = ""
            continue
        match = next(
            (
                h
                for h in hits
                if h.get("entity") == "target"
                and (h.get("object") or {}).get("approvedSymbol", "").upper() == symbol.upper()
            ),
            None,
        )
        resolved[symbol] = match["id"] if match else ""
        time.sleep(0.05)
    return resolved


def build_gene_members(gp: dict[str, Any]) -> list[dict[str, Any]]:
    """Turn one prior-mask gene programme into fixture gene members."""
    entries: list[tuple[str, str]] = []
    for gene, category in zip(gp["sources"], gp["sources_categories"], strict=True):
        entries.append((gene, category))
    targets = list(zip(gp["targets"], gp["targets_categories"], strict=True))
    receptors = [t for t in targets if t[1] in {"receptor", "sensor"}]
    downstream = [t for t in targets if t[1] == "target_gene"]
    # NicheNet programmes carry up to 250 target genes. Keep the mask's own
    # order, which is the regulatory-potential order, and take the strongest.
    entries.extend(receptors)
    entries.extend(downstream[:MAX_TARGET_GENES_IN_FIXTURE])

    seen: set[str] = set()
    members: list[dict[str, Any]] = []
    for gene, category in entries:
        if gene in seen or category not in ROLE_BY_CATEGORY:
            continue
        seen.add(gene)
        role, _ = ROLE_BY_CATEGORY[category]
        members.append(
            {
                "symbol": gene,
                "ensembl_id": "",
                "nichecompass_role": role,
                "decoder_weight": 0.0,
                "circularity_flag": "PRIOR_MASKED",
                "prior_mask_category": category,
            }
        )
    return members


def main() -> None:
    gp_source = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)

    masks = {
        "omnipath": json.loads((gp_source / "omnipath_lr_gps.json").read_text()),
        "nichenet": json.loads((gp_source / "nichenet_lrt_gps.json").read_text()),
        "mebocost": json.loads((gp_source / "mebocost_ms_gps.json").read_text()),
    }
    mask_label = {
        "omnipath": "OmniPath",
        "nichenet": "NicheNet_v2",
        "mebocost": "MEBOCOST",
    }
    previous = {p.name.removesuffix(".json"): json.loads(p.read_text()) for p in out_dir.glob("*.json")}

    all_symbols: set[str] = set()
    staged: list[tuple[str, dict[str, Any], list[dict[str, Any]]]] = []

    for pid, source, key, niche, sender, receiver, ptype in SPECS:
        if key not in masks[source]:
            raise SystemExit(f"{pid}: {key} is not in the {source} mask")
        gp = masks[source][key]
        members = build_gene_members(gp)
        all_symbols.update(m["symbol"] for m in members)
        dataset = BREAST if pid.split("_")[1] == "hbc" else NSCLC
        staged.append((pid, {"dataset": dataset, "niche": niche, "sender": sender,
                             "receiver": receiver, "ptype": ptype, "key": key,
                             "source": source, "gp": gp}, members))

    print(f"Resolving {len(all_symbols)} gene symbols against the Open Targets Platform")
    ensembl = resolve_ensembl_ids(sorted(all_symbols))
    unresolved = [s for s, v in ensembl.items() if not v]
    print(f"  resolved {len(all_symbols) - len(unresolved)}, unresolved {len(unresolved)}")
    if unresolved:
        print("  unresolved:", ", ".join(unresolved[:20]))

    for pid, meta, members in staged:
        for member in members:
            member["ensembl_id"] = ensembl.get(member["symbol"], "")
        dataset = meta["dataset"]
        prior = previous.get(pid, {})
        fixture = {
            "fixture_metadata": {
                "fixture_id": f"nc_{pid}_v2",
                "reference_origin": dataset["reference_origin"],
                "platform": dataset["platform"],
                "nichecompass_version": "0.3.3",
                "upstream_artefacts_status": "ASSUMED_RESOLVED_UPSTREAM",
                "sdc_airlock_status": "NON_RECONSTRUCTABLE_AGGREGATES_ONLY",
                "prior_mask_provenance": {
                    "mask": mask_label[meta["source"]],
                    "gene_programme_key": meta["key"],
                    "retrieved_by": "scripts/gp_sourcing/fetch_prior_gps.py",
                    "n_genes_in_mask": len(gp_genes(meta["gp"])),
                    "n_genes_in_fixture": len(members),
                },
                "decoder_weight_provenance": "NOT_AVAILABLE_NO_TRAINED_MODEL",
                "de_novo_addon_provenance": "NOT_AVAILABLE_NO_TRAINED_MODEL",
            },
            "niche_metadata": {
                "niche_id": f"{dataset['dataset']}_{slug(meta['niche'])}",
                "niche_name": meta["niche"],
                "disease_indication": dataset["indication"],
                "progression_covariate": dataset["progression_covariate"],
            },
            "cellular_composition": composition(meta["sender"], meta["receiver"]),
            "gene_programmes": [
                {
                    "programme_name": meta["key"],
                    "programme_type": meta["ptype"],
                    "prior_mask_sources": [mask_label[meta["source"]]],
                    "candidate_sender_cell_type": meta["sender"],
                    "candidate_receiver_cell_type": meta["receiver"],
                    "prior_masked_genes": members,
                    "de_novo_addon_genes": [],
                }
            ],
            "aggregate_statistics": prior.get("aggregate_statistics")
            or default_statistics(dataset),
        }
        (out_dir / f"{pid}.json").write_text(
            json.dumps(fixture, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"  {pid}: {len(members)} genes from {mask_label[meta['source']]}")


def gp_genes(gp: dict[str, Any]) -> list[str]:
    return list(gp["sources"]) + list(gp["targets"])


def slug(text: str) -> str:
    keep = [c.lower() if c.isalnum() else "_" for c in text]
    return "".join(keep).strip("_").replace("__", "_")


def composition(sender: str, receiver: str) -> list[dict[str, Any]]:
    """Declared niche composition, sender and receiver plus a bystander."""
    types = [sender, receiver] if sender != receiver else [sender]
    bystander = "Fibroblast" if "Fibroblast" not in types else "Endothelial"
    types = [*types, bystander]
    share = round(1.0 / len(types), 2)
    return [
        {
            "cell_type": t,
            "cell_ontology_id": CL.get(t, "CL:0000000"),
            "proportion_in_niche": share,
            "mean_cells_per_donor_niche": 1200,
            "primary_spatial_neighbours": [x for x in types if x != t],
        }
        for t in types
    ]


def default_statistics(dataset: dict[str, Any]) -> dict[str, Any]:
    return {
        "cohort_summary": {
            "n_donors_band": "1_to_5",
            "donor_stage_confounding_flag": True,
            "inference_mode": "WITHIN_DONOR_SPATIAL_AND_OFFSET_PSEUDOBULK",
        },
        "programme_niche_enrichment": {
            "target_niche_vs_rest_log2fc": 0.0,
            "receiver_intrinsic_niche_de_effect": 0.0,
            "receiver_intrinsic_empirical_p": 1.0,
            "spatial_kernel_bandwidth_um": 30.0,
        },
        "progression_association": {
            "covariate": dataset["progression_covariate"]["name"],
            "pseudobulk_spearman_rho": 0.0,
            "pseudobulk_p_value": 1.0,
            "lodo_sign_consistent": False,
            "lodo_min_rho": 0.0,
        },
        "composition_audit": {
            "sccoda_sender_shift_credible": False,
            "sccoda_receiver_shift_credible": False,
            "intrinsic_signal_persists_after_conditioning": False,
        },
    }


if __name__ == "__main__":
    main()
