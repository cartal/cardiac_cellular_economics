"""Nucleus-only counts, from the transcripts marked as falling inside a nucleus.

This is what makes the segmentation-spillover gate a real test rather than a
simulation: the whole-cell matrix carries whatever the segmentation assigned to
the cell, and this one carries only transcripts the instrument placed inside the
nucleus boundary.
"""
import numpy as np, pyarrow.parquet as pq, sys

OUT = "data/cohorts"
TX = "data/raw/xenium_prime5k/transcripts.parquet"
QV_MIN = 20.0

wc = np.load(f"{OUT}/wholecell.npz", allow_pickle=True)
cell_id = wc["cell_id"].astype(str)
genes = wc["genes"].astype(str)
n_cells, n_genes = len(cell_id), len(genes)

cell_order = np.argsort(cell_id)
cell_sorted = cell_id[cell_order]
gene_order = np.argsort(genes)
gene_sorted = genes[gene_order]

nuc_sub = np.zeros((n_cells, n_genes), dtype=np.int32)
nuc_total = np.zeros(n_cells, dtype=np.int32)
cell_total = np.zeros(n_cells, dtype=np.int32)      # qv-filtered whole-cell total
fov_of_cell = np.full(n_cells, -1, dtype=np.int32)
fov_names: dict[str, int] = {}

pf = pq.ParquetFile(TX)
cols = ["cell_id", "overlaps_nucleus", "feature_name", "qv", "is_gene", "fov_name"]
for i in range(pf.num_row_groups):
    t = pf.read_row_group(i, columns=cols)
    is_gene = t.column("is_gene").to_numpy(zero_copy_only=False)
    qv = t.column("qv").to_numpy(zero_copy_only=False)
    ok = is_gene & (qv >= QV_MIN)
    if not ok.any():
        continue
    cid = np.asarray(t.column("cell_id").to_pylist(), dtype=object)[ok]
    pos = np.searchsorted(cell_sorted, cid)
    pos = np.clip(pos, 0, n_cells - 1)
    valid = cell_sorted[pos] == cid
    ci = cell_order[pos[valid]]

    nuc = t.column("overlaps_nucleus").to_numpy(zero_copy_only=False)[ok][valid].astype(bool)
    feat = np.asarray(t.column("feature_name").to_pylist(), dtype=object)[ok][valid]
    fov = np.asarray(t.column("fov_name").to_pylist(), dtype=object)[ok][valid]

    np.add.at(cell_total, ci, 1)
    np.add.at(nuc_total, ci[nuc], 1)

    gpos = np.searchsorted(gene_sorted, feat)
    gpos = np.clip(gpos, 0, n_genes - 1)
    gvalid = gene_sorted[gpos] == feat
    gi = gene_order[gpos[gvalid]]
    ci_g = ci[gvalid]
    nuc_g = nuc[gvalid]
    np.add.at(nuc_sub, (ci_g[nuc_g], gi[nuc_g]), 1)

    unseen = fov_of_cell[ci] < 0
    if unseen.any():
        for c, fv in zip(ci[unseen], fov[unseen]):
            if fov_of_cell[c] < 0:
                fov_of_cell[c] = fov_names.setdefault(fv, len(fov_names))

    if i % 20 == 0:
        print(f"row group {i}/{pf.num_row_groups}", flush=True)

np.savez_compressed(
    f"{OUT}/nucleus.npz",
    nucleus_counts=nuc_sub,
    nucleus_total=nuc_total,
    cell_total_qv=cell_total,
    fov=fov_of_cell,
    fov_names=np.array(sorted(fov_names, key=fov_names.get)),
)
print("fovs", len(fov_names), "median nucleus fraction",
      np.median(nuc_total[cell_total > 0] / cell_total[cell_total > 0]))
