"""A small, reproducible imaging-based spatial cohort to run the executor on.

There is no downloadable toy object in ``Lotfollahi-lab/nichecompass`` or in
``Lotfollahi-lab/nichecompass-reproducibility``: the reproducibility repository
ships the simulation recipe (``analysis/data_simulation/data_simulation.R``,
an SRTsim cell-cell-interaction simulation) and the gene-programme priors, not
the matrices. This module is a Python port of that recipe's design, kept
deliberately small so a whole cohort builds in seconds on a laptop.

What it keeps from the reference recipe:

- a region map: each niche has its own cell-type composition, as in SRTsim's
  ``region_cell_map``;
- a k-nearest-neighbour spatial graph, with the reference default of six
  neighbours used for the interaction term;
- a gene programme with several source (ligand) and several target genes, whose
  target genes are raised in receiver cells that neighbour a ligand-high sender;
- negative-binomial counts with a zero-inflation term.

What it adds, because the executor has to be tested against them:

- a donor cohort with an ordinal progression covariate, where cell-type
  composition *also* shifts with the covariate, so the composition confound is
  genuinely present rather than assumed away;
- segmentation spillover, as a fraction of each cell's neighbours' transcripts
  added to its whole-cell counts, with a clean nucleus-only layer kept beside
  it, so the spillover gate has something to bite on;
- a decoy programme whose apparent niche-level change is *entirely* a
  composition shift, with no within-cell-type state change at all. A calibrated
  executor must refute the decoy and support the real programme.

Nothing here is real tissue. It exists so the statistics can be computed, the
gates exercised and the loop run end to end before proprietary data is touched.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

# Cell types present in the simulated breast-carcinoma-like cohort.
CELL_TYPES: tuple[str, ...] = (
    "Invasive_Tumour_Epithelial",
    "Myofibroblast_CAF",
    "SPP1_Macrophage",
    "CD8_Exhausted_T_Cell",
    "Vascular_Endothelial",
)

# Niche definitions: baseline cell-type composition per niche.
NICHE_COMPOSITION: dict[str, dict[str, float]] = {
    "Tumour-Stroma Fibrotic Interface": {
        "Invasive_Tumour_Epithelial": 0.30,
        "Myofibroblast_CAF": 0.30,
        "SPP1_Macrophage": 0.20,
        "CD8_Exhausted_T_Cell": 0.13,
        "Vascular_Endothelial": 0.07,
    },
    "Tumour_Core": {
        "Invasive_Tumour_Epithelial": 0.70,
        "Myofibroblast_CAF": 0.10,
        "SPP1_Macrophage": 0.08,
        "CD8_Exhausted_T_Cell": 0.07,
        "Vascular_Endothelial": 0.05,
    },
    "Lymphoid_Aggregate": {
        "Invasive_Tumour_Epithelial": 0.10,
        "Myofibroblast_CAF": 0.15,
        "SPP1_Macrophage": 0.15,
        "CD8_Exhausted_T_Cell": 0.52,
        "Vascular_Endothelial": 0.08,
    },
    "Vascular_Stroma": {
        "Invasive_Tumour_Epithelial": 0.12,
        "Myofibroblast_CAF": 0.38,
        "SPP1_Macrophage": 0.12,
        "CD8_Exhausted_T_Cell": 0.10,
        "Vascular_Endothelial": 0.28,
    },
}

# The real programme: SPP1 from macrophages onto myofibroblast CAFs. The gene
# symbols are exactly those of the SPP1_combined_GP programme in
# data/toy_nichecompass_fixture.json, so the panel carries the programme the
# pipeline is asked to test rather than a stand-in for it.
SPP1_LIGANDS: tuple[str, ...] = ("SPP1",)
SPP1_RECEPTORS: tuple[str, ...] = ("CD44", "ITGAV", "ITGB1")
SPP1_TARGETS: tuple[str, ...] = (
    "FN1",
    "MMP9",
    "TIMP1",
    "VEGFA",
    "POSTN",
    "CTHRC1",
    "THBS2",
    "INHBA",
    "COL11A1",
    "SFRP4",
)

# The decoy programme: its niche-level rise is pure composition, no state change.
DECOY_LIGANDS: tuple[str, ...] = ("CXCL9",)
DECOY_TARGETS: tuple[str, ...] = ("DECOY1", "DECOY2", "DECOY3", "DECOY4")

# Filler genes, so the signature is scored against a background rather than alone.
N_FILLER_GENES = 180


@dataclass
class CohortConfig:
    """Everything that makes the cohort reproducible."""

    dataset_id: str = "nc_toy_xenium_like_v1"
    n_donors: int = 12
    cells_per_donor: int = 1800
    # 1800 cells over an 800 micron square is about one cell per 355 square
    # microns, which is the order of density an imaging panel gives, and dense
    # enough that a 30 micron contact radius is informative.
    field_microns: float = 800.0
    k_neighbours: int = 6
    contact_radius_microns: float = 30.0
    # Strength of the genuine, within-cell-type, contact-dependent state change.
    contact_effect: float = 1.60
    # How much the genuine effect grows with the donor's progression score.
    contact_effect_per_stage: float = 0.50
    # How much the SPP1 macrophage fraction in the target niche grows per stage.
    composition_shift_per_stage: float = 0.045
    # Fraction of a cell's neighbours' transcripts that leak into its whole-cell
    # counts. Imaging-based segmentation spillover, in one number.
    spillover_fraction: float = 0.18
    base_mu: float = 0.42
    dispersion: float = 0.97
    zero_inflation: float = 0.022
    seed: int = 20261221
    stage_levels: tuple[int, ...] = (0, 1, 2, 3)
    cell_type_names: tuple[str, ...] = CELL_TYPES
    niche_names: tuple[str, ...] = field(
        default_factory=lambda: tuple(NICHE_COMPOSITION.keys())
    )


@dataclass
class Cohort:
    """A cohort, held as plain arrays so no spatial stack is required.

    Simulated or real. `donor` is whatever unit replication is blocked on: real
    donors where there are several, otherwise the fields of view of a single
    section, which is weaker and must be said so in the provenance.
    """

    dataset_id: str
    genes: list[str]
    counts: np.ndarray  # whole-cell counts, with spillover
    nucleus_counts: np.ndarray  # nucleus-only counts, spillover-free
    coords: np.ndarray  # (n_cells, 2) micron coordinates
    donor: np.ndarray  # donor id per cell
    cell_type: np.ndarray  # cell-type label per cell
    niche: np.ndarray  # niche label per cell
    donor_stage: dict[str, int]  # donor -> ordinal progression score
    config: CohortConfig

    @property
    def n_cells(self) -> int:
        return int(self.counts.shape[0])

    @property
    def n_donors(self) -> int:
        return len(self.donor_stage)

    def gene_index(self, symbol: str) -> int:
        return self.genes.index(symbol)

    def checksum(self) -> str:
        """A digest of the matrices, so a result names the data it was computed on."""
        h = hashlib.sha256()
        h.update(self.dataset_id.encode("utf-8"))
        h.update(np.ascontiguousarray(self.counts, dtype=np.int64).tobytes())
        h.update(np.ascontiguousarray(self.nucleus_counts, dtype=np.int64).tobytes())
        h.update(np.ascontiguousarray(self.coords, dtype=np.float64).tobytes())
        h.update("|".join(self.genes).encode("utf-8"))
        h.update("|".join(self.donor.tolist()).encode("utf-8"))
        return h.hexdigest()

    def to_npz(self, path: str | Path) -> Path:
        """Write the cohort to a single compressed .npz file."""
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(
            out,
            dataset_id=np.array(self.dataset_id),
            genes=np.array(self.genes),
            counts=self.counts.astype(np.int32),
            nucleus_counts=self.nucleus_counts.astype(np.int32),
            coords=self.coords.astype(np.float32),
            donor=self.donor,
            cell_type=self.cell_type,
            niche=self.niche,
            donor_ids=np.array(list(self.donor_stage.keys())),
            donor_stages=np.array(list(self.donor_stage.values()), dtype=np.int32),
            config=np.array(repr(self.config)),
        )
        return out

    @classmethod
    def from_npz(cls, path: str | Path) -> Cohort:
        with np.load(Path(path), allow_pickle=False) as z:
            donor_stage = {
                str(k): int(v) for k, v in zip(z["donor_ids"], z["donor_stages"], strict=True)
            }
            return cls(
                dataset_id=str(z["dataset_id"]),
                genes=[str(g) for g in z["genes"]],
                counts=z["counts"].astype(np.int64),
                nucleus_counts=z["nucleus_counts"].astype(np.int64),
                coords=z["coords"].astype(np.float64),
                donor=z["donor"].astype(str),
                cell_type=z["cell_type"].astype(str),
                niche=z["niche"].astype(str),
                donor_stage=donor_stage,
                config=CohortConfig(),
            )

    def to_anndata(self) -> Any:
        """Return the cohort as an AnnData object, if anndata is installed."""
        try:
            import anndata as ad
            import pandas as pd
        except ImportError as exc:  # pragma: no cover - optional dependency
            raise ImportError(
                "anndata and pandas are needed for to_anndata(); install the 'spatial' extra."
            ) from exc

        obs = pd.DataFrame(
            {
                "donor_id": self.donor,
                "cell_type": self.cell_type,
                "niche": self.niche,
                "progression_score": [self.donor_stage[d] for d in self.donor],
            }
        )
        obs.index = [f"cell_{i:06d}" for i in range(self.n_cells)]
        var = pd.DataFrame(index=self.genes)
        adata = ad.AnnData(X=self.counts.astype(np.float32), obs=obs, var=var)
        adata.layers["nucleus_only"] = self.nucleus_counts.astype(np.float32)
        adata.obsm["spatial"] = self.coords
        adata.uns["dataset_id"] = self.dataset_id
        adata.uns["niche_composition"] = NICHE_COMPOSITION
        return adata


def _gene_panel() -> list[str]:
    genes = list(SPP1_LIGANDS) + list(SPP1_RECEPTORS) + list(SPP1_TARGETS)
    genes += list(DECOY_LIGANDS) + list(DECOY_TARGETS)
    genes += [f"FILLER{i:03d}" for i in range(N_FILLER_GENES)]
    return genes


def _niche_fields(rng: np.random.Generator, cfg: CohortConfig) -> tuple[np.ndarray, np.ndarray]:
    """Place niche centres and return (centres, labels-of-centres).

    Each niche gets two or three centres per section, so niches form patches
    rather than one blob, which is what makes the local-density control matter.
    """
    centres: list[np.ndarray] = []
    labels: list[str] = []
    for niche in cfg.niche_names:
        for _ in range(3):
            centres.append(rng.uniform(0.0, cfg.field_microns, size=2))
            labels.append(niche)
    return np.asarray(centres), np.asarray(labels)


def _assign_niches(coords: np.ndarray, centres: np.ndarray, centre_labels: np.ndarray) -> np.ndarray:
    """Nearest-centre assignment, so niches tile the section."""
    d2 = ((coords[:, None, :] - centres[None, :, :]) ** 2).sum(axis=2)
    return centre_labels[np.argmin(d2, axis=1)]


def _composition_for(niche: str, stage: int, cfg: CohortConfig) -> np.ndarray:
    """Cell-type probabilities in a niche at a given progression stage.

    In the target niche the SPP1 macrophage fraction rises with stage and the
    tumour epithelial fraction falls to compensate. This is the composition
    confound, put in on purpose: a programme scored over the whole niche will
    look as though it rises with stage even where no cell changed its state.
    """
    base = dict(NICHE_COMPOSITION[niche])
    if niche == "Tumour-Stroma Fibrotic Interface":
        shift = cfg.composition_shift_per_stage * stage
        base["SPP1_Macrophage"] += shift
        base["Invasive_Tumour_Epithelial"] = max(0.02, base["Invasive_Tumour_Epithelial"] - shift)
    probs = np.array([base[ct] for ct in cfg.cell_type_names], dtype=float)
    return probs / probs.sum()


def _knn_graph(coords: np.ndarray, k: int) -> np.ndarray:
    """Indices of the k nearest neighbours of every cell, excluding itself."""
    from scipy.spatial import cKDTree

    tree = cKDTree(coords)
    _, idx = tree.query(coords, k=k + 1)
    return np.asarray(idx)[:, 1:]


def _radius_neighbours(coords: np.ndarray, radius: float) -> list[np.ndarray]:
    from scipy.spatial import cKDTree

    tree = cKDTree(coords)
    return [np.asarray(n, dtype=int) for n in tree.query_ball_point(coords, r=radius)]


def simulate_cohort(cfg: CohortConfig | None = None) -> Cohort:
    """Build the whole cohort. Deterministic for a given config."""
    cfg = cfg or CohortConfig()
    rng = np.random.default_rng(cfg.seed)
    genes = _gene_panel()
    g_index = {g: i for i, g in enumerate(genes)}
    n_genes = len(genes)

    donors = [f"donor_{i:02d}" for i in range(cfg.n_donors)]
    # Stages are balanced across donors, so donor is not perfectly confounded
    # with stage; the executor still reports the imbalance it finds.
    stages = [cfg.stage_levels[i % len(cfg.stage_levels)] for i in range(cfg.n_donors)]
    donor_stage = dict(zip(donors, stages, strict=True))

    all_counts: list[np.ndarray] = []
    all_nucleus: list[np.ndarray] = []
    all_coords: list[np.ndarray] = []
    all_donor: list[np.ndarray] = []
    all_ct: list[np.ndarray] = []
    all_niche: list[np.ndarray] = []

    for donor in donors:
        stage = donor_stage[donor]
        n = cfg.cells_per_donor
        coords = rng.uniform(0.0, cfg.field_microns, size=(n, 2))
        centres, centre_labels = _niche_fields(rng, cfg)
        niche = _assign_niches(coords, centres, centre_labels)

        cell_type = np.empty(n, dtype=object)
        for niche_name in cfg.niche_names:
            mask = niche == niche_name
            if not mask.any():
                continue
            probs = _composition_for(niche_name, stage, cfg)
            cell_type[mask] = rng.choice(cfg.cell_type_names, size=int(mask.sum()), p=probs)
        cell_type = cell_type.astype(str)

        # Baseline negative-binomial counts, zero-inflated, as in the reference recipe.
        mu = np.full((n, n_genes), cfg.base_mu)

        # Cell-type identity genes, so cell types are separable without the programme.
        for ct_i, ct in enumerate(cfg.cell_type_names):
            rows = cell_type == ct
            id_genes = [g_index[f"FILLER{j:03d}"] for j in range(ct_i * 12, ct_i * 12 + 12)]
            mu[np.ix_(rows, id_genes)] *= 4.0

        # The ligand is expressed by its sender cell type.
        spp1 = g_index["SPP1"]
        mu[cell_type == "SPP1_Macrophage", spp1] *= 9.0
        decoy_lig = g_index["CXCL9"]
        mu[cell_type == "CD8_Exhausted_T_Cell", decoy_lig] *= 7.0

        # Receptors sit on the receiver cell type.
        for rec in SPP1_RECEPTORS:
            mu[cell_type == "Myofibroblast_CAF", g_index[rec]] *= 3.0

        # The decoy programme's target genes are a fixed property of the
        # macrophage cell type. They never change state; only the macrophage
        # fraction changes with stage, which is exactly the confound.
        for tgt in DECOY_TARGETS:
            mu[cell_type == "SPP1_Macrophage", g_index[tgt]] *= 5.0

        # The real programme: within-cell-type, contact-dependent induction of
        # the ECM targets in CAFs that neighbour a ligand-high macrophage.
        sender_rows = np.where(cell_type == "SPP1_Macrophage")[0]
        receiver_rows = np.where(cell_type == "Myofibroblast_CAF")[0]
        neighbours = _radius_neighbours(coords, cfg.contact_radius_microns)
        sender_set = set(sender_rows.tolist())
        in_contact = np.zeros(n, dtype=bool)
        for r in receiver_rows:
            if sender_set.intersection(neighbours[r].tolist()):
                in_contact[r] = True

        effect = cfg.contact_effect + cfg.contact_effect_per_stage * stage
        induced = receiver_rows[in_contact[receiver_rows]]
        for tgt in SPP1_TARGETS:
            mu[induced, g_index[tgt]] *= 1.0 + effect
        # Baseline ECM tone in all CAFs, so the targets are not contact-exclusive.
        for tgt in SPP1_TARGETS:
            mu[receiver_rows, g_index[tgt]] *= 2.2

        size = cfg.dispersion
        p = size / (size + mu)
        nucleus = rng.negative_binomial(size, p)
        nucleus = nucleus * (rng.random(nucleus.shape) > cfg.zero_inflation)

        # Segmentation spillover: a fraction of each cell's k nearest
        # neighbours' transcripts is added to its whole-cell counts.
        knn = _knn_graph(coords, cfg.k_neighbours)
        neighbour_mean = nucleus[knn].mean(axis=1)
        leak = rng.poisson(cfg.spillover_fraction * neighbour_mean)
        whole = nucleus + leak

        all_counts.append(whole)
        all_nucleus.append(nucleus)
        all_coords.append(coords)
        all_donor.append(np.full(n, donor))
        all_ct.append(cell_type)
        all_niche.append(niche)

    return Cohort(
        dataset_id=cfg.dataset_id,
        genes=genes,
        counts=np.vstack(all_counts).astype(np.int64),
        nucleus_counts=np.vstack(all_nucleus).astype(np.int64),
        coords=np.vstack(all_coords),
        donor=np.concatenate(all_donor),
        cell_type=np.concatenate(all_ct),
        niche=np.concatenate(all_niche),
        donor_stage=donor_stage,
        config=cfg,
    )


# The simulator's product is a Cohort like any other; the old name still works.
ToyCohort = Cohort
