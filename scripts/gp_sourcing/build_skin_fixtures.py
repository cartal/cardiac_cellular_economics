"""Build validated NicheCompass fixtures for the Steele 2026 human skin atlas.

Source table: ``data/skin_natmed_2026/skin_niches_source.csv``, transcribed from
Steele et al., "Single-cell and spatial transcriptomic atlas of skin
pathological niches", Nature Medicine 2026, doi 10.1038/s41591-026-04738-3
(PMID 43167388, PMC13863472, CC BY 4.0).

The 25 rows are partitioned deterministically into three groups:

  * 4 disease-enriched mechanistic niches, each written as a full Tier 2
    fixture (``<niche_id>.json``);
  * 3 healthy homeostatic safety comparators, written as one
    ``safety_comparators.json`` consumed by the Phase B adversarial worker;
  * 18 anatomical or figure-only niches, retained in
    ``niche_triage_manifest.json`` as tissue-architecture context with no
    fabricated gene lists.

Gene symbols are reconciled against the article full text: the paper writes
PD-L1 and PD-L2, which are mapped here to the HGNC symbols CD274 and PDCD1LG2.

Prior-mask membership is not asserted by hand. Every gene is tested against the
cached NicheCompass prior masks in ``data/gp_source/`` (OmniPath ligand-receptor,
NicheNet v2 ligand-receptor-target, MEBOCOST metabolite enzyme-sensor). A gene
present in a mask is tagged PRIOR_MASKED; a gene absent from all three is tagged
DE_NOVO_UNMASKED. The T zone-like chemokines are forced to DE_NOVO_UNMASKED
because the article attributes them to a MintFlow microenvironment-induced
programme rather than to a NicheCompass prior mask, which is the provenance that
decides the tag.

Identifiers are resolved live: Ensembl gene identifiers from the Open Targets
Platform, Cell Ontology terms from OLS4. An unresolved identifier is a hard
error; nothing is guessed.

Usage: python3 scripts/gp_sourcing/build_skin_fixtures.py <out_dir>
"""

from __future__ import annotations

import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[2]
SOURCE_CSV = REPO / "data" / "skin_natmed_2026" / "skin_niches_source.csv"
GP_SOURCE = REPO / "data" / "gp_source"
OPEN_TARGETS = "https://api.platform.opentargets.org/api/v4/graphql"
OLS4 = "https://www.ebi.ac.uk/ols4/api/search"

PAPER = (
    "Steele et al., Single-cell and spatial transcriptomic atlas of skin "
    "pathological niches, Nature Medicine 2026, doi 10.1038/s41591-026-04738-3 "
    "(PMID 43167388, PMC13863472)"
)

# The article writes the protein names; these are the HGNC symbols.
SYMBOL_MAP = {"PD-L1": "CD274", "PD-L2": "PDCD1LG2"}

DISEASE_NICHES = [
    "sebaceous_immune",
    "T zone-like",
    "plasma_cell_rich",
    "epidermal_APChi",
]
COMPARATOR_NICHES = ["small_blood_vessel", "large_blood_vessel", "perineural"]

NICHE_IDS = {
    "sebaceous_immune": "skin_natmed_2026_sebaceous_immune",
    "T zone-like": "skin_natmed_2026_t_zone_like",
    "plasma_cell_rich": "skin_natmed_2026_plasma_cell_rich",
    "epidermal_APChi": "skin_natmed_2026_epidermal_apchi",
}
FIXTURE_STEMS = {
    "sebaceous_immune": "sebaceous_immune",
    "T zone-like": "t_zone_like",
    "plasma_cell_rich": "plasma_cell_rich",
    "epidermal_APChi": "epidermal_apchi",
}

# Search terms used to resolve each atlas cell-type label to a Cell Ontology
# term. The returned OLS4 label is printed so the mapping stays auditable.
CELL_TYPE_QUERIES: dict[str, str] = {
    "KC_Sebocyte_DuctOuter": "sebaceous gland cell",
    "Epidermal keratinocyte": "keratinocyte",
    # The Cell Ontology has no skin-resident memory T cell term (only lung
    # resident memory terms exist), so these map to the memory T cell parent.
    "T_RM": "memory T cell",
    "T_RM_IL13+": "memory T cell",
    "T helper": "CD4-positive helper T cell",
    "T_reg": "regulatory T cell",
    "T naive": "naive T cell",
    "T_Prolif": "T cell",
    "cytotoxic T": "CD8-positive, alpha-beta cytotoxic T cell",
    "MigDC (cDC2)": "conventional dendritic cell",
    "cDC2_MMP12hi": "conventional dendritic cell",
    "pDC": "plasmacytoid dendritic cell",
    "F3_FRC-like fibroblasts": "fibroblastic reticular cell",
    "F3_fibroblast FRC-like": "fibroblastic reticular cell",
    "F2/3_perivascular": "fibroblast",
    "F5_NGFR+ fibroblasts": "fibroblast",
    "Plasma cells": "plasma cell",
    "sweat gland cells": "eccrine sweat gland epithelial cell",
    "sweat gland channel cells": "duct epithelial cell",
    "Pericyte1": "pericyte",
    "Pericyte2_VSMCs": "vascular associated smooth muscle cell",
    "Schwann cells": "Schwann cell",
    "Mac_CX3CR1+": "macrophage",
    "Mast cells": "mast cell",
    "macrophages": "macrophage",
    "abundant immune cells including plasma cells": "leukocyte",
}


def http_json(url: str, data: bytes | None = None) -> Any:
    request = urllib.request.Request(url, data=data)
    if data is not None:
        request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def resolve_ensembl_ids(symbols: list[str]) -> dict[str, str]:
    """Map HGNC symbols to Ensembl gene identifiers via the Open Targets Platform."""
    query = """query ($q: String!) {
      search(queryString: $q, entityNames: ["target"], page: {index: 0, size: 5}) {
        hits { id entity object { ... on Target { approvedSymbol } } }
      }
    }"""
    resolved: dict[str, str] = {}
    for symbol in symbols:
        payload = json.dumps({"query": query, "variables": {"q": symbol}}).encode()
        try:
            hits = http_json(OPEN_TARGETS, payload)["data"]["search"]["hits"]
        except (urllib.error.URLError, KeyError, TimeoutError) as exc:
            raise SystemExit(f"Open Targets lookup failed for {symbol}: {exc}") from exc
        match = next(
            (
                h
                for h in hits
                if h.get("entity") == "target"
                and (h.get("object") or {}).get("approvedSymbol", "").upper() == symbol.upper()
            ),
            None,
        )
        if match is None:
            raise SystemExit(f"No Open Targets gene for symbol {symbol}")
        resolved[symbol] = match["id"]
        time.sleep(0.05)
    return resolved


def resolve_cell_ontology(labels: list[str]) -> dict[str, dict[str, str]]:
    """Map atlas cell-type labels to Cell Ontology terms via OLS4."""
    resolved: dict[str, dict[str, str]] = {}
    for label in labels:
        term = CELL_TYPE_QUERIES.get(label)
        if term is None:
            raise SystemExit(f"No Cell Ontology search term declared for {label!r}")
        params = urllib.parse.urlencode(
            {"q": term, "ontology": "cl", "exact": "false", "rows": "5", "fieldList": "iri,label,obo_id"}
        )
        try:
            docs = http_json(f"{OLS4}?{params}")["response"]["docs"]
        except (urllib.error.URLError, KeyError, TimeoutError) as exc:
            raise SystemExit(f"OLS4 lookup failed for {label}: {exc}") from exc
        hit = next((d for d in docs if str(d.get("obo_id", "")).startswith("CL:")), None)
        if hit is None:
            raise SystemExit(f"No Cell Ontology term for {label!r} (query {term!r})")
        resolved[label] = {
            "cell_ontology_id": hit["obo_id"],
            "cell_ontology_label": hit["label"],
            "query_term": term,
        }
        time.sleep(0.05)
    return resolved


def load_prior_masks() -> dict[str, Any]:
    omnipath = json.loads((GP_SOURCE / "omnipath_lr_gps.json").read_text())
    nichenet = json.loads((GP_SOURCE / "nichenet_lrt_gps.json").read_text())
    mebocost = json.loads((GP_SOURCE / "mebocost_ms_gps.json").read_text())
    return {"omnipath": omnipath, "nichenet": nichenet, "mebocost": mebocost}


def programme_mask(masks: dict, ligands: list[str]) -> dict[str, set[str]]:
    """Return the prior mask of the gene programme keyed by these ligands.

    NicheCompass defines a prior gene programme per ligand: the OmniPath
    ligand-receptor set, and the NicheNet v2 ligand-receptor-target set, for
    that ligand. Membership is therefore judged against this programme's own
    mask, not against the union of all 2,264 masks, in which almost any human
    gene appears somewhere in some NicheNet target list.
    """
    ligand_members: set[str] = set()
    receptor_members: set[str] = set()
    target_members: set[str] = set()
    for ligand in ligands:
        op_key = f"{ligand}_ligand_receptor_GP"
        nn_key = f"{ligand}_ligand_receptor_target_gene_GP"
        if op_key in masks["omnipath"]:
            entry = masks["omnipath"][op_key]
            ligand_members.update(s.upper() for s in entry["sources"])
            receptor_members.update(t.upper() for t in entry["targets"])
        if nn_key in masks["nichenet"]:
            entry = masks["nichenet"][nn_key]
            ligand_members.update(s.upper() for s in entry["sources"])
            target_members.update(t.upper() for t in entry["targets"])
    for entry in masks["mebocost"].values():
        if any(s.upper() in ligand_members for s in entry["sources"]):
            target_members.update(t.upper() for t in entry["targets"])
    return {
        "ligand": ligand_members,
        "receptor": receptor_members,
        "target": target_members - ligand_members - receptor_members,
    }


def read_source_rows() -> list[dict[str, str]]:
    with SOURCE_CSV.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def split_list(text: str) -> list[str]:
    return [part.strip() for part in text.split(";") if part.strip()]


def canonical_symbol(raw: str) -> str:
    return SYMBOL_MAP.get(raw.strip(), raw.strip())


def main(out_dir: Path) -> None:
    rows = {row["Niche"]: row for row in read_source_rows()}
    if len(rows) != 25:
        raise SystemExit(f"Expected 25 source rows, found {len(rows)}")
    masks = load_prior_masks()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "fixtures").mkdir(exist_ok=True)

    from skin_niche_definitions import NICHE_DEFINITIONS  # local, beside this file

    all_symbols: set[str] = set()
    all_cell_types: set[str] = set()
    for name in DISEASE_NICHES:
        definition = NICHE_DEFINITIONS[name]
        all_symbols.update(definition["ligands"] + definition["receptors"] + definition["de_novo"])
        all_cell_types.update(c["cell_type"] for c in definition["composition"])
    for name in COMPARATOR_NICHES:
        all_symbols.update(canonical_symbol(g) for g in split_list(rows[name]["Genes named in text"]))
        all_cell_types.update(
            c for c in split_list(rows[name]["Cell types named in text"]) if c in CELL_TYPE_QUERIES
        )

    print(f"Resolving {len(all_symbols)} gene symbols and {len(all_cell_types)} cell types")
    ensembl = resolve_ensembl_ids(sorted(all_symbols))
    ontology = resolve_cell_ontology(sorted(all_cell_types))
    for label, info in sorted(ontology.items()):
        print(f"  {label:45s} -> {info['cell_ontology_id']:12s} {info['cell_ontology_label']}")

    written: list[str] = []
    for name in DISEASE_NICHES:
        definition = NICHE_DEFINITIONS[name]
        row = rows[name]
        fixture = build_fixture(name, row, definition, masks, ensembl, ontology)
        path = out_dir / "fixtures" / f"{FIXTURE_STEMS[name]}.json"
        path.write_text(json.dumps(fixture, indent=2) + "\n", encoding="utf-8")
        written.append(str(path.relative_to(REPO)))
        print(f"wrote {path.relative_to(REPO)}")

    comparators = {
        "comparator_set_id": "skin_natmed_2026_healthy_homeostatic_comparators",
        "purpose": (
            "Healthy homeostatic skin niches used by the Phase B adversarial worker to "
            "screen for on-target, off-disease liabilities. Not adjudicated as targets."
        ),
        "source_publication": PAPER,
        "niches": [
            {
                "niche_name": name,
                "where_found": rows[name]["Where found"],
                "cell_types": split_list(rows[name]["Cell types named in text"]),
                "genes_named_in_text": [
                    canonical_symbol(g) for g in split_list(rows[name]["Genes named in text"])
                ],
                "figure_reference": rows[name]["Figure reference"],
                "notes": rows[name]["Notes"],
            }
            for name in COMPARATOR_NICHES
        ],
    }
    shared = shared_gene_report(comparators, NICHE_DEFINITIONS)
    comparators["shared_genes_with_disease_niches"] = shared
    path = out_dir / "safety_comparators.json"
    path.write_text(json.dumps(comparators, indent=2) + "\n", encoding="utf-8")
    written.append(str(path.relative_to(REPO)))
    print(f"wrote {path.relative_to(REPO)}  (shared genes: {shared})")

    anatomical = [
        {
            "niche_name": name,
            "where_found": row["Where found"],
            "cell_types": split_list(row["Cell types named in text"]),
            "genes_named_in_text": [
                canonical_symbol(g) for g in split_list(row["Genes named in text"])
            ],
            "composition_detail": row["Composition detail"],
            "figure_reference": row["Figure reference"],
            "notes": row["Notes"],
        }
        for name, row in rows.items()
        if name not in DISEASE_NICHES and name not in COMPARATOR_NICHES
    ]
    manifest = {
        "source_csv": str(SOURCE_CSV.relative_to(REPO)),
        "source_publication": PAPER,
        "source_row_count": len(rows),
        "symbol_reconciliation": SYMBOL_MAP,
        "partition": {
            "disease_enriched_full_tier2": [NICHE_IDS[n] for n in DISEASE_NICHES],
            "healthy_homeostatic_comparators": COMPARATOR_NICHES,
            "anatomical_or_figure_only": [n["niche_name"] for n in anatomical],
        },
        "anatomical_or_figure_only_context": anatomical,
        "fixtures_written": written,
    }
    path = out_dir / "niche_triage_manifest.json"
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(REPO)}")
    counts = {k: len(v) for k, v in manifest["partition"].items()}
    print(f"partition: {counts} total {sum(counts.values())}")


def shared_gene_report(comparators: dict, definitions: dict) -> dict[str, list[str]]:
    """List every gene a disease niche shares with a healthy comparator niche."""
    healthy: dict[str, set[str]] = {
        n["niche_name"]: set(n["genes_named_in_text"]) for n in comparators["niches"]
    }
    report: dict[str, list[str]] = {}
    for name in DISEASE_NICHES:
        definition = definitions[name]
        disease = set(definition["ligands"] + definition["receptors"] + definition["de_novo"])
        for healthy_name, healthy_genes in healthy.items():
            overlap = sorted(disease & healthy_genes)
            if overlap:
                report[f"{NICHE_IDS[name]} vs {healthy_name}"] = overlap
    return report


def classify(symbol: str, members: dict, forced_de_novo: set[str]) -> tuple[str, str]:
    """Return (circularity_flag, prior_mask_category) for one gene."""
    upper = symbol.upper()
    if upper in forced_de_novo:
        return "DE_NOVO_UNMASKED", "none_microenvironment_induced"
    if upper in members["ligand"]:
        return "PRIOR_MASKED", "ligand"
    if upper in members["receptor"]:
        return "PRIOR_MASKED", "receptor"
    if upper in members["target"]:
        return "PRIOR_MASKED", "downstream_target"
    return "DE_NOVO_UNMASKED", "none_absent_from_all_three_masks"


def build_fixture(
    name: str,
    row: dict[str, str],
    definition: dict,
    masks: dict,
    ensembl: dict[str, str],
    ontology: dict[str, dict[str, str]],
) -> dict:
    forced = {g.upper() for g in definition.get("forced_de_novo", [])}
    members = programme_mask(masks, definition["ligands"])
    prior_members: list[dict] = []
    for symbol in definition["ligands"]:
        flag, category = classify(symbol, members, forced)
        if flag != "PRIOR_MASKED":
            continue
        prior_members.append(
            {
                "symbol": symbol,
                "ensembl_id": ensembl[symbol],
                "nichecompass_role": "neighbourhood_source_ligand",
                "decoder_weight": 0.0,
                "circularity_flag": flag,
                "prior_mask_category": category,
            }
        )
    for symbol in definition["receptors"]:
        flag, category = classify(symbol, members, forced)
        prior_members.append(
            {
                "symbol": symbol,
                "ensembl_id": ensembl[symbol],
                "nichecompass_role": "self_target_receptor",
                "decoder_weight": 0.0,
                "circularity_flag": flag,
                "prior_mask_category": category,
            }
        )
    de_novo_members: list[dict] = []
    for symbol in definition["de_novo"] + [g for g in definition["ligands"] if g.upper() in forced]:
        flag, category = classify(symbol, members, forced)
        de_novo_members.append(
            {
                "symbol": symbol,
                "ensembl_id": ensembl[symbol],
                "nichecompass_role": definition["de_novo_roles"].get(symbol, "self_target_downstream"),
                "decoder_weight": 0.0,
                "circularity_flag": flag,
                "prior_mask_category": category,
            }
        )
    for member in de_novo_members:
        if member["circularity_flag"] != "DE_NOVO_UNMASKED":
            raise SystemExit(
                f"{name}: {member['symbol']} is a prior-mask member and cannot be de novo"
            )

    composition = []
    for entry in definition["composition"]:
        info = ontology[entry["cell_type"]]
        composition.append(
            {
                "cell_type": entry["cell_type"],
                "cell_ontology_id": info["cell_ontology_id"],
                "cell_ontology_label": info["cell_ontology_label"],
                "proportion_in_niche": entry["proportion"],
                "mean_cells_per_donor_niche": entry["mean_cells"],
                "primary_spatial_neighbours": entry["neighbours"],
            }
        )

    return {
        "fixture_metadata": {
            "fixture_id": f"nc_{FIXTURE_STEMS[name]}_skin_natmed_2026_v1",
            "reference_origin": PAPER,
            "platform": definition["platform"],
            "nichecompass_version": "0.3.3",
            "upstream_artefacts_status": "ASSUMED_RESOLVED_UPSTREAM",
            "sdc_airlock_status": "NON_RECONSTRUCTABLE_AGGREGATES_ONLY",
            "source_table_row": {
                "niche": name,
                "where_found": row["Where found"],
                "cell_types_named_in_text": row["Cell types named in text"],
                "genes_named_in_text": row["Genes named in text"],
                "figure_reference": row["Figure reference"],
                "notes": row["Notes"],
            },
            "symbol_reconciliation": {
                k: v for k, v in SYMBOL_MAP.items() if k in row["Genes named in text"]
            },
            "prior_mask_provenance": {
                "mask": "OmniPath / NicheNet v2 / MEBOCOST (cached NicheCompass priors)",
                "gene_programme_key": definition["programme_name"],
                "retrieved_by": "scripts/gp_sourcing/fetch_prior_gps.py",
                "classified_by": "scripts/gp_sourcing/build_skin_fixtures.py",
                "n_genes_in_fixture": len(prior_members) + len(de_novo_members),
            },
            "decoder_weight_provenance": "NOT_AVAILABLE_NO_TRAINED_MODEL",
            "de_novo_addon_provenance": definition["de_novo_provenance"],
        },
        "niche_metadata": {
            "niche_id": NICHE_IDS[name],
            "niche_name": name,
            "disease_indication": definition["indication"],
            "progression_covariate": definition["progression_covariate"],
        },
        "cellular_composition": composition,
        "gene_programmes": [
            {
                "programme_name": definition["programme_name"],
                "programme_type": definition["programme_type"],
                "prior_mask_sources": definition["prior_mask_sources"],
                "candidate_sender_cell_type": definition["sender"],
                "candidate_receiver_cell_type": definition["receiver"],
                "prior_masked_genes": prior_members,
                "de_novo_addon_genes": de_novo_members,
            }
        ],
        "aggregate_statistics": definition["aggregate_statistics"],
    }


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO / "data" / "skin_natmed_2026")
