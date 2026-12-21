"""Fetch the three NicheCompass prior gene-programme masks for human.

NicheCompass builds its prior mask from OmniPath ligand-receptor interactions,
NicheNet v2 ligand-receptor-target interactions, and MEBOCOST metabolite
enzyme-sensor interactions. ``nichecompass.utils.gene_programs`` does this with
the ``omnipath`` Python client; that client cannot be installed here, because
its ``docrep`` dependency no longer builds, so the OmniPath part is reproduced
against the same REST service with the same filters:

  * datasets omnipath, pathwayextra, ligrecextra, as ``import_intercell_network``
    includes them;
  * source annotated ligand and target annotated receptor in the generic
    functional intercell aspect;
  * ``curation_effort >= 2``;
  * protein complexes resolved into their member genes;
  * receptors grouped by ligand, named ``<LIGAND>_ligand_receptor_GP``.

``license=commercial`` is pinned on every OmniPath request, as the licence
policy in ``configs/licence_policy.yaml`` requires.

Usage: python3 scripts/gp_sourcing/fetch_prior_gps.py <out_dir> <mebocost_dir>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

OMNIPATH = "https://omnipathdb.org"
NICHENET_LR = "https://zenodo.org/record/7074291/files/lr_network_human_21122021.rds"
NICHENET_LT = (
    "https://zenodo.org/record/7074291/files/ligand_target_matrix_nsga2r_final.rds"
)
MAX_TARGET_GENES_PER_GP = 250


def _read_tsv(url: str) -> pd.DataFrame:
    return pd.read_csv(url, sep="\t", low_memory=False)


def fetch_omnipath_lr_gps(min_curation_effort: int = 2) -> dict:
    """Reproduce extract_gp_dict_from_omnipath_lr_interactions over the REST API."""
    ligands = _read_tsv(
        f"{OMNIPATH}/intercell?parent=ligand&scope=generic&aspect=functional"
        "&license=commercial&format=tsv"
    )
    receptors = _read_tsv(
        f"{OMNIPATH}/intercell?parent=receptor&scope=generic&aspect=functional"
        "&license=commercial&format=tsv"
    )
    interactions = _read_tsv(
        f"{OMNIPATH}/interactions?datasets=omnipath,pathwayextra,ligrecextra"
        "&genesymbols=1&fields=curation_effort,sources,references"
        "&license=commercial&format=tsv"
    )

    ligand_ids = set(ligands.loc[ligands["parent"] == "ligand", "uniprot"])
    receptor_ids = set(receptors.loc[receptors["parent"] == "receptor", "uniprot"])
    lr = interactions[
        interactions["source"].isin(ligand_ids)
        & interactions["target"].isin(receptor_ids)
        & (interactions["curation_effort"] >= min_curation_effort)
    ].copy()

    def resolve(uniprot: str, genesymbol: str) -> list[str]:
        # OmniPath marks a complex in the uniprot column; the matching
        # genesymbol column joins the members with underscores.
        if str(uniprot).startswith("COMPLEX:"):
            return str(genesymbol).split("_")
        return [str(genesymbol)]

    gp_dict: dict[str, dict] = {}
    for ligand_symbol, rows in lr.groupby("source_genesymbol"):
        sources = sorted({
            gene
            for uniprot, symbol in zip(rows["source"], rows["source_genesymbol"], strict=True)
            for gene in resolve(uniprot, symbol)
        })
        targets = sorted({
            gene
            for uniprot, symbol in zip(rows["target"], rows["target_genesymbol"], strict=True)
            for gene in resolve(uniprot, symbol)
        })
        gp_dict[f"{ligand_symbol}_ligand_receptor_GP"] = {
            "sources": sources,
            "targets": targets,
            "sources_categories": ["ligand"] * len(sources),
            "targets_categories": ["receptor"] * len(targets),
            "prior_mask_source": "OmniPath",
            "n_curated_interactions": int(len(rows)),
            "min_curation_effort": int(rows["curation_effort"].min()),
            "references": sorted({
                reference
                for field in rows["references"].dropna()
                for reference in str(field).split(";")
            })[:40],
        }
    return gp_dict


def build_nichenet_lrt_gps(
    out_dir: Path,
    keep_target_genes_ratio: float = 1.0,
    max_n_target_genes_per_gp: int = 250,
) -> dict:
    """Reproduce extract_gp_dict_from_nichenet_lrt_interactions for human v2.

    Parameters follow analysis/data_analysis/train_nichecompass_reference_model.py
    in the reproducibility repository, which used ratio 1.0 and 250 target genes.
    """
    import numpy as np
    import pyreadr

    lr = pyreadr.read_r(str(out_dir / "nichenet_lr_network_human.rds"))[None]
    matrix = pyreadr.read_r(str(out_dir / "nichenet_ligand_target_matrix.rds"))[None]

    grouped = lr.groupby("from")["to"].agg(list).reset_index()
    values = matrix.values
    sorted_per_gp = np.flip(np.sort(values, axis=0), axis=0)
    per_gp_threshold = pd.Series(
        sorted_per_gp[min(max_n_target_genes_per_gp, len(sorted_per_gp) - 1), :],
        index=matrix.columns,
    )
    all_scores = np.flip(np.sort(values.flatten()))
    all_gps_threshold = all_scores[int((len(all_scores) - 1) * keep_target_genes_ratio)]

    gp_dict: dict[str, dict] = {}
    for ligand in matrix.columns:
        rows = grouped.loc[grouped["from"] == ligand, "to"]
        if rows.empty:
            continue
        receptors = list(rows.values[0])
        column = matrix[ligand]
        keep = (column > all_gps_threshold) & (column > per_gp_threshold[ligand])
        target_genes = [g for g, k in keep.items() if k and g not in receptors]
        gp_dict[f"{ligand}_ligand_receptor_target_gene_GP"] = {
            "sources": [ligand],
            "targets": receptors + target_genes,
            "sources_categories": ["ligand"],
            "targets_categories": ["receptor"] * len(receptors)
            + ["target_gene"] * len(target_genes),
            "prior_mask_source": "NicheNet_v2",
            "n_receptors": len(receptors),
            "n_target_genes": len(target_genes),
        }
    return gp_dict


def load_mebocost_gps(mebocost_dir: Path) -> dict:
    """Reproduce extract_gp_dict_from_mebocost_ms_interactions for human."""
    enzymes = pd.read_csv(mebocost_dir / "human_metabolite_enzymes.tsv", sep="\t")
    sensors = pd.read_csv(mebocost_dir / "human_metabolite_sensors.tsv", sep="\t")

    names = sensors[["HMDB_ID", "standard_metName"]].drop_duplicates().set_index("HMDB_ID")

    # Only enzymes for which the metabolite is the reaction product.
    enzymes = enzymes[enzymes["direction"] == "product"]
    unrolled = []
    for _, row in enzymes.iterrows():
        for gene in str(row["gene"]).split("; "):
            unrolled.append({"HMDB_ID": row["HMDB_ID"], "gene_name": gene.split("[")[0]})
    enzyme_genes = (
        pd.DataFrame(unrolled)
        .groupby("HMDB_ID")
        .agg({"gene_name": lambda x: sorted(set(x))})
        .rename(columns={"gene_name": "enzyme_genes"})
    )
    sensor_genes = (
        sensors.groupby("HMDB_ID")
        .agg({"Gene_name": lambda x: sorted(set(x))})
        .rename(columns={"Gene_name": "sensor_genes"})
    )
    joined = enzyme_genes.join(sensor_genes, how="inner").join(names)

    gp_dict: dict[str, dict] = {}
    for hmdb_id, row in joined.iterrows():
        name = str(row["standard_metName"])
        gp_dict[f"{name}_metabolite_enzyme_sensor_GP"] = {
            "sources": list(row["enzyme_genes"]),
            "targets": list(row["sensor_genes"]),
            "sources_categories": ["enzyme"] * len(row["enzyme_genes"]),
            "targets_categories": ["sensor"] * len(row["sensor_genes"]),
            "prior_mask_source": "MEBOCOST",
            "hmdb_id": str(hmdb_id),
        }
    return gp_dict


def main() -> None:
    out_dir = Path(sys.argv[1])
    mebocost_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)

    omnipath_gps = fetch_omnipath_lr_gps()
    (out_dir / "omnipath_lr_gps.json").write_text(
        json.dumps(omnipath_gps, indent=1, sort_keys=True), encoding="utf-8"
    )
    print(f"OmniPath ligand-receptor GPs: {len(omnipath_gps)}")

    nichenet_gps = build_nichenet_lrt_gps(out_dir)
    (out_dir / "nichenet_lrt_gps.json").write_text(
        json.dumps(nichenet_gps, indent=1, sort_keys=True), encoding="utf-8"
    )
    print(f"NicheNet v2 ligand-receptor-target GPs: {len(nichenet_gps)}")

    mebocost_gps = load_mebocost_gps(mebocost_dir)
    (out_dir / "mebocost_ms_gps.json").write_text(
        json.dumps(mebocost_gps, indent=1, sort_keys=True), encoding="utf-8"
    )
    print(f"MEBOCOST metabolite enzyme-sensor GPs: {len(mebocost_gps)}")


if __name__ == "__main__":
    main()
