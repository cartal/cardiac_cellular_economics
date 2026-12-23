"""Turn the Xenium breast section into a Cohort the executor can run on.

Cell types come from marker scores, not from a trained model: the dataset ships
no annotations. Niches come from clustering each cell's neighbourhood
composition, which is a stand-in for NicheCompass's own niche assignment, since
training that needs a GPU. Both are stated in the run's notes rather than
implied to be the paper's labels.
"""
from __future__ import annotations

import json
import sys

import numpy as np


from nichecompass_agent.spatial.simulate import Cohort, CohortConfig  # noqa: E402

OUT = "data/cohorts"
RNG = np.random.default_rng(20261221)

MARKERS = {
    "Invasive_Tumour_Epithelial": ["EPCAM", "CDH1", "ERBB2", "ESR1"],
    "Vascular_Endothelial": ["PECAM1", "CLDN5", "EGFL7", "CDH5"],
    "Myofibroblast_CAF": ["PDGFRA", "PDGFRB", "DCN", "LUM", "FAP", "THY1"],
    "Macrophage_Myeloid": ["CD68", "ITGAX", "MRC1", "CD163", "CSF1R", "C1QC", "AIF1", "MSR1"],
    "T_Cell": ["CD3D", "CD3E", "CD2", "TRAC", "CD8A", "IL7R"],
    "B_Plasma": ["MS4A1", "CD79A", "MZB1"],
    "Mural": ["MYH11", "RGS5", "NOTCH3"],
}

MIN_COUNTS = 20          # a cell with fewer gene counts cannot be typed honestly
N_NICHES = 10
K_NEIGHBOURS = 30
NICHE_ITERS = 60


def main() -> None:
    wc = np.load(f"{OUT}/wholecell.npz", allow_pickle=True)
    nu = np.load(f"{OUT}/nucleus.npz", allow_pickle=True)
    genes = [str(g) for g in wc["genes"]]
    counts = wc["counts"].astype(np.int64)
    nucleus_counts = nu["nucleus_counts"].astype(np.int64)
    coords = np.column_stack([wc["x"], wc["y"]]).astype(np.float64)
    total = wc["total_gene_counts"].astype(np.float64)
    fov = nu["fov"].astype(int)
    gidx = {g: i for i, g in enumerate(genes)}

    keep = (total >= MIN_COUNTS) & (fov >= 0)
    print(f"cells {len(total)}, typed {keep.sum()} after the {MIN_COUNTS}-count floor")

    # Marker scores on CP10k log1p, z-scored per gene so one bright gene cannot
    # carry a whole label.
    norm = np.log1p(counts[keep] / np.maximum(total[keep, None], 1.0) * 1e4)
    z = (norm - norm.mean(0)) / np.maximum(norm.std(0), 1e-9)
    labels = list(MARKERS)
    scores = np.column_stack(
        [z[:, [gidx[g] for g in MARKERS[lab] if g in gidx]].mean(1) for lab in labels]
    )
    best = scores.argmax(1)
    top = scores[np.arange(len(best)), best]
    cell_type = np.full(len(total), "Unassigned", dtype=object)
    typed = np.where(keep)[0]
    assigned = top >= 0.0                       # below this no marker set stands out
    cell_type[typed[assigned]] = [labels[b] for b in best[assigned]]
    cell_type = cell_type.astype(str)
    for lab in labels + ["Unassigned"]:
        n = int((cell_type == lab).sum())
        print(f"  {lab:<28} {n:>7} {n / len(cell_type):6.1%}")

    # Niches: k-means on the cell-type composition of each cell's K nearest
    # neighbours. Lloyd's algorithm, written out because sklearn is not a
    # dependency of this package.
    from scipy.spatial import cKDTree

    tree = cKDTree(coords)
    _, nb = tree.query(coords, k=K_NEIGHBOURS + 1, workers=-1)
    nb = np.asarray(nb)[:, 1:]
    code = np.array([labels.index(c) if c in labels else len(labels) for c in cell_type])
    comp = np.zeros((len(total), len(labels) + 1), dtype=np.float32)
    for j in range(nb.shape[1]):
        np.add.at(comp, (np.arange(len(total)), code[nb[:, j]]), 1.0)
    # Untyped neighbours carry no composition information, so the vector is over
    # the typed ones only; a neighbourhood with none falls back to uniform.
    comp = comp[:, : len(labels)]
    denom = comp.sum(1, keepdims=True)
    comp = np.where(denom > 0, comp / np.maximum(denom, 1e-9), 1.0 / len(labels)).astype(np.float32)

    centres = comp[RNG.choice(len(comp), N_NICHES, replace=False)].copy()
    for it in range(NICHE_ITERS):
        d = ((comp[:, None, :] - centres[None, :, :]) ** 2).sum(-1) if False else None
        # chunked assignment, to stay inside memory
        assign = np.empty(len(comp), dtype=np.int32)
        for s in range(0, len(comp), 100_000):
            e = min(s + 100_000, len(comp))
            assign[s:e] = ((comp[s:e, None, :] - centres[None]) ** 2).sum(-1).argmin(1)
        new = np.stack(
            [comp[assign == k].mean(0) if (assign == k).any() else centres[k]
             for k in range(N_NICHES)]
        )
        shift = float(np.abs(new - centres).max())
        centres = new
        if shift < 1e-4:
            print(f"  niches converged at iteration {it}")
            break

    niche_names = []
    for k in range(N_NICHES):
        order = np.argsort(centres[k])[::-1]
        parts = [labels[o] for o in order[:2] if centres[k][o] >= 0.15]
        niche_names.append("+".join(p.replace("_", " ") for p in parts) or "Mixed")
    seen: dict[str, int] = {}
    for i, n in enumerate(niche_names):
        seen[n] = seen.get(n, 0) + 1
        if seen[n] > 1:
            niche_names[i] = f"{n} {seen[n]}"
    niche = np.array([niche_names[a] for a in assign])
    print("\nniches:")
    for k, n in enumerate(niche_names):
        m = assign == k
        print(f"  {n:<44} {m.sum():>7} cells  "
              + ", ".join(f"{labels[o]} {centres[k][o]:.2f}"
                          for o in np.argsort(centres[k])[::-1][:3]))

    # Replication blocks. A single section has no donors, so the unit is a
    # spatial block. The instrument's 353 fields of view are too small: the
    # median one holds about twelve endothelial cells, far below the
    # pre-registered floor of fifty per block, so a first run qualified two
    # blocks out of 287 and measured nothing. A 6 x 6 grid over the section
    # gives 36 blocks of roughly 1.8 by 2.7 mm, 23 of which clear the floor for
    # the sparsest receiver type. The grid is chosen from the cell-type map, not
    # from any test result.
    GRID = 6
    xi = np.clip(((coords[:, 0] - coords[:, 0].min())
                  / (np.ptp(coords[:, 0]) + 1e-9) * GRID).astype(int), 0, GRID - 1)
    yi = np.clip(((coords[:, 1] - coords[:, 1].min())
                  / (np.ptp(coords[:, 1]) + 1e-9) * GRID).astype(int), 0, GRID - 1)
    blocks = np.array([f"block_{a:d}_{b:d}" for a, b in zip(xi, yi)])
    cohort = Cohort(
        dataset_id="xenium_prime_5k_human_breast_cancer_ffpe",
        genes=genes,
        counts=counts,
        nucleus_counts=nucleus_counts,
        coords=coords,
        donor=blocks,
        cell_type=cell_type,
        niche=niche,
        donor_stage={b: 0 for b in sorted(set(blocks.tolist()))},
        config=CohortConfig(k_neighbours=K_NEIGHBOURS, contact_radius_microns=30.0),
    )
    cohort.to_npz(f"{OUT}/xenium_cohort.npz")
    json.dump(
        {"niche_names": niche_names, "cell_types": labels,
         "n_blocks": len(set(blocks.tolist())), "n_fovs": int(fov.max() + 1),
         "checksum": cohort.checksum()},
        open(f"{OUT}/xenium_cohort_meta.json", "w"), indent=1,
    )
    print("\nchecksum", cohort.checksum()[:16], "blocks", len(set(blocks.tolist())))


if __name__ == "__main__":
    main()
