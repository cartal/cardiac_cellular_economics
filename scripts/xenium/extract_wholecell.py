"""Whole-cell counts for the marker/signature gene subset, plus coordinates."""
import h5py, numpy as np, pandas as pd, scipy.sparse as sp, json

OUT = "data/cohorts"
H5 = "data/raw/xenium_prime5k/cell_feature_matrix.h5"
CELLS = "data/raw/xenium_prime5k/cells.csv.gz"

GENES = ["MMP9","VEGFA","POSTN","CTHRC1","THBS2","INHBA","COL11A1","SFRP4",
         "CD44","ITGAV","ITGB5",
         "CD68","ITGAX","MRC1","CD163","CSF1R","C1QC","AIF1","FCGR3A","MSR1",
         "PDGFRA","PDGFRB","DCN","LUM","FAP","THY1",
         "EPCAM","ERBB2","ESR1","CDH1",
         "CD3D","CD3E","CD2","CD8A","IL7R","TRAC",
         "PECAM1","CLDN5","EGFL7","CDH5",
         "MS4A1","CD79A","MZB1",
         "MYH11","RGS5","NOTCH3",
         "VEGFA","KDR","FLT1","NRP1","DLL4","ANGPT2","PLVAP","ESM1","INSR","COL4A1","CSF1","IL34","CSF1R","SPI1","TREM2","APOE","GPNMB","ANGPT1","TEK","CD34","ACKR1","SELE","ICAM1"]

f = h5py.File(H5, "r")
names = np.array([x.decode() for x in f["matrix/features/name"][:]])
ftype = np.array([x.decode() for x in f["matrix/features/feature_type"][:]])
barcodes = np.array([x.decode() for x in f["matrix/barcodes"][:]])
n_feat, n_cells = f["matrix/shape"][:]

gene_rows = {g: i for i, g in enumerate(names) if ftype[i] == "Gene Expression"}
GENES = [g for g in GENES if g in gene_rows]
keep = [gene_rows[g] for g in GENES]
keep_arr = np.array(keep)

# CSC over cells: indptr length n_cells+1, indices are feature rows.
M = sp.csc_matrix(
    (f["matrix/data"][:], f["matrix/indices"][:], f["matrix/indptr"][:]),
    shape=(int(n_feat), int(n_cells)),
)
sub = np.asarray(M[keep_arr, :].todense()).T.astype(np.int32)   # cells x genes

gene_mask = np.array([ftype[i] == "Gene Expression" for i in range(int(n_feat))])
total_gene_counts = np.asarray(M[gene_mask, :].sum(axis=0)).ravel().astype(np.int32)

cells = pd.read_csv(CELLS)
assert list(cells["cell_id"]) == list(barcodes), "cell order mismatch"

np.savez_compressed(
    f"{OUT}/wholecell.npz",
    counts=sub,
    genes=np.array(GENES),
    cell_id=barcodes,
    x=cells["x_centroid"].to_numpy(np.float32),
    y=cells["y_centroid"].to_numpy(np.float32),
    total_gene_counts=total_gene_counts,
    cell_area=cells["cell_area"].to_numpy(np.float32),
    nucleus_area=cells["nucleus_area"].to_numpy(np.float32),
)
print("cells", sub.shape, "median total gene counts", np.median(total_gene_counts))
