"""The spatial statistics tier: deterministic, sealed-spec, no language model.

Before this module existed, every number that decided a verdict arrived as a
hand-written field in the input JSON, including the composition boolean that the
adjudicator gates on. This module computes those numbers from a cohort.

The division of labour the reports ask for is enforced structurally:

- the executor takes a :class:`SpatialTestSpec` that is already sealed, and
  refuses to run if the specification no longer matches its digest;
- it never edits the specification, and emits only the typed result;
- every result carries the specification digest and a digest of the data.

**The composition confound is the hard gate.** The contrast is within one
receiver cell type, between contacting cells and non-contacting cells matched on
local density, baseline state and depth, inside the same donor and niche. A
programme whose niche-level rise disappears under that contrast is a composition
shift, not a change in how a cell uses the programme, and is refuted.

**Segmentation spillover is the user's to correct upstream**, as
docs/architecture.md states, so it is not tested by default. Setting
`SpatialTestSpec.test_segmentation_spillover` adds a nucleus-only arm and a
neighbour-subtracted arm and gates on how much of the effect survives; that is
for running on raw data, not for data that arrived already decontaminated.
"""

from __future__ import annotations

import numpy as np

from nichecompass_agent.spatial.simulate import Cohort
from nichecompass_agent.spatial.spec import (
    ArmResult,
    CompositionResult,
    MoranResult,
    NullModel,
    ProgressionResult,
    SpatialTestResult,
    SpatialTestSpec,
    SpilloverResult,
    assert_sealed,
)

# --------------------------------------------------------------------------
# Small statistical helpers, kept dependency-light on purpose.
# --------------------------------------------------------------------------


def _normalise(counts: np.ndarray) -> np.ndarray:
    """Counts per 10k, log1p. The usual single-cell normalisation."""
    depth = counts.sum(axis=1, keepdims=True).astype(float)
    depth[depth == 0] = 1.0
    return np.log1p(counts / depth * 1e4)


def scaled_rank_score(expr: np.ndarray, signature_idx: list[int]) -> np.ndarray:
    """A UCell-style rank score of a gene set, per cell.

    Genes are ranked within each cell, the signature's mean rank is taken, and
    the result is scaled to [0, 1] with 1 meaning the signature sits at the top
    of that cell's expression. Rank-based scoring is used because it is robust
    to dropout and to the depth differences that imaging panels produce.
    """
    n_genes = expr.shape[1]
    order = np.argsort(np.argsort(-expr, axis=1, kind="stable"), axis=1)
    sig_ranks = order[:, signature_idx].mean(axis=1)
    return 1.0 - sig_ranks / max(n_genes - 1, 1)


def eligible_genes(
    counts: np.ndarray, rows: np.ndarray, min_prop: float, min_total: int
) -> np.ndarray:
    """Genes that clear the detection floor within one cell type.

    Gene filtering is done per cell type, as the best practices book recommends,
    because a gene detected in almost no receiver cell contributes noise to a
    rank score without contributing signal.
    """
    if len(rows) == 0:
        return np.ones(counts.shape[1], dtype=bool)
    block = counts[rows]
    prop = (block > 0).mean(axis=0)
    total = block.sum(axis=0)
    return (prop >= min_prop) & (total >= min_total)


def _spearman(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    from scipy.stats import spearmanr

    if len(x) < 3 or np.std(x) == 0 or np.std(y) == 0:
        return 0.0, 1.0
    res = spearmanr(x, y)
    return float(res.statistic), float(res.pvalue)


def _standardise(mat: np.ndarray) -> np.ndarray:
    mu = mat.mean(axis=0, keepdims=True)
    sd = mat.std(axis=0, keepdims=True)
    sd[sd == 0] = 1.0
    return (mat - mu) / sd


def _cohens_d(a: np.ndarray, b: np.ndarray) -> float:
    """Standardised mean difference, pooled standard deviation."""
    if len(a) < 2 or len(b) < 2:
        return 0.0
    na, nb = len(a), len(b)
    sp2 = ((na - 1) * np.var(a, ddof=1) + (nb - 1) * np.var(b, ddof=1)) / max(na + nb - 2, 1)
    if sp2 <= 0:
        return 0.0
    return float((a.mean() - b.mean()) / np.sqrt(sp2))


def _bootstrap_ci(
    a: np.ndarray, b: np.ndarray, rng: np.random.Generator, n: int = 400
) -> tuple[float, float]:
    if len(a) < 2 or len(b) < 2:
        return 0.0, 0.0
    draws = np.empty(n)
    for i in range(n):
        draws[i] = _cohens_d(rng.choice(a, len(a), replace=True), rng.choice(b, len(b), replace=True))
    return float(np.percentile(draws, 2.5)), float(np.percentile(draws, 97.5))


# --------------------------------------------------------------------------
# Cohort-level quantities
# --------------------------------------------------------------------------


def _local_density(coords: np.ndarray, radius: float) -> np.ndarray:
    from scipy.spatial import cKDTree

    tree = cKDTree(coords)
    return np.array([len(n) - 1 for n in tree.query_ball_point(coords, r=radius)], dtype=float)


def _contact_mask(
    coords: np.ndarray,
    receiver_rows: np.ndarray,
    ligand_high_sender_rows: np.ndarray,
    radius: float,
) -> np.ndarray:
    """True for receiver cells with a ligand-high sender inside the radius."""
    from scipy.spatial import cKDTree

    if len(ligand_high_sender_rows) == 0:
        return np.zeros(len(receiver_rows), dtype=bool)
    sender_tree = cKDTree(coords[ligand_high_sender_rows])
    counts = sender_tree.query_ball_point(coords[receiver_rows], r=radius, return_length=True)
    return np.asarray(counts) > 0


def _match_controls(
    covariates: np.ndarray,
    treated: np.ndarray,
    control: np.ndarray,
    max_distance: float,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray]:
    """Nearest-neighbour matching on standardised covariates, without replacement.

    Distance-adjusted propensity matching is the spatial template here; no large
    peer-reviewed study does full propensity matching of receiver cells on both
    state and local density at scale in imaging data, so this is a deliberately
    plain implementation: standardise the covariates, match each treated cell to
    its nearest unused control, and drop any pair further apart than the
    specification allows.
    """
    from scipy.spatial import cKDTree

    if len(treated) == 0 or len(control) == 0:
        return np.array([], dtype=int), np.array([], dtype=int)

    z = _standardise(covariates)
    tree = cKDTree(z[control])
    k = min(len(control), 25)
    dists, idx = tree.query(z[treated], k=k)
    dists = np.atleast_2d(dists)
    idx = np.atleast_2d(idx)

    order = rng.permutation(len(treated))
    used: set[int] = set()
    matched_t: list[int] = []
    matched_c: list[int] = []
    for t_pos in order:
        for d, c_pos in zip(dists[t_pos], idx[t_pos], strict=True):
            if d > max_distance:
                break
            c_pos = int(c_pos)
            if c_pos in used:
                continue
            used.add(c_pos)
            matched_t.append(int(treated[t_pos]))
            matched_c.append(int(control[c_pos]))
            break
    return np.array(matched_t, dtype=int), np.array(matched_c, dtype=int)


def _density_strata(density: np.ndarray, n_strata: int = 5) -> np.ndarray:
    """Quantile bins of local density, used by the structure-preserving null."""
    if len(density) == 0:
        return np.array([], dtype=int)
    edges = np.quantile(density, np.linspace(0, 1, n_strata + 1)[1:-1])
    return np.digitize(density, edges)


# --------------------------------------------------------------------------
# The contact-conditioned contrast, which is the adjudicating statistic
# --------------------------------------------------------------------------


def _contact_contrast(
    cohort: Cohort,
    spec: SpatialTestSpec,
    expr: np.ndarray,
    arm_name: str,
    matrix_name: str,
    rng: np.random.Generator,
    sig_idx: list[int],
) -> ArmResult:
    score = scaled_rank_score(expr, sig_idx)
    ligand_idx = cohort.gene_index(spec.sender.ligand)
    density_all = _local_density(cohort.coords, spec.k_microns * 2.0)

    # Baseline state of the receiver, built from genes outside the signature so
    # that the matching covariate cannot be the outcome in disguise.
    non_sig = [i for i in range(expr.shape[1]) if i not in sig_idx]
    rng_cols = rng.choice(non_sig, size=min(40, len(non_sig)), replace=False)
    baseline_block = expr[:, rng_cols]
    baseline_pc1 = _standardise(baseline_block) @ np.ones(baseline_block.shape[1]) / np.sqrt(
        baseline_block.shape[1]
    )
    depth = expr.sum(axis=1)

    donor_effects: list[float] = []
    all_treated: list[np.ndarray] = []
    all_control: list[np.ndarray] = []
    donor_of_pair: list[np.ndarray] = []

    for donor in sorted(cohort.donor_stage):
        in_donor = (cohort.donor == donor) & (cohort.niche == spec.niche)
        receiver_rows = np.where(in_donor & (cohort.cell_type == spec.receiver.cell_type))[0]
        sender_rows = np.where(in_donor & (cohort.cell_type == spec.sender.cell_type))[0]
        if len(receiver_rows) < spec.receiver.n_min_per_donor or len(sender_rows) < 5:
            continue

        # Ligand-high senders, by the rule the specification names.
        lig = expr[sender_rows, ligand_idx]
        cut = np.quantile(lig, 2.0 / 3.0)
        ligand_high = sender_rows[lig >= cut]

        contact = _contact_mask(cohort.coords, receiver_rows, ligand_high, spec.k_microns)
        treated = receiver_rows[contact]
        control = receiver_rows[~contact]
        if len(treated) < 10 or len(control) < 10:
            continue

        covariates = np.column_stack(
            [density_all[receiver_rows], baseline_pc1[receiver_rows], depth[receiver_rows]]
        )
        pos = {row: i for i, row in enumerate(receiver_rows)}
        t_pos = np.array([pos[r] for r in treated])
        c_pos = np.array([pos[r] for r in control])
        m_t_pos, m_c_pos = _match_controls(
            covariates, t_pos, c_pos, spec.matching.max_standardised_distance, rng
        )
        if len(m_t_pos) < 10:
            continue
        m_treated = receiver_rows[m_t_pos]
        m_control = receiver_rows[m_c_pos]

        donor_effects.append(_cohens_d(score[m_treated], score[m_control]))
        all_treated.append(m_treated)
        all_control.append(m_control)
        donor_of_pair.append(np.full(len(m_treated) + len(m_control), donor))

    if not donor_effects:
        return ArmResult(
            arm=arm_name,
            matrix=matrix_name,
            n_contact=0,
            n_matched_control=0,
            effect=0.0,
            effect_ci_low=0.0,
            effect_ci_high=0.0,
            empirical_p=1.0,
            n_donors_contributing=0,
            donor_sign_agreement=0.0,
            donor_sign_consistent=False,
            notes="no donor met the minimum receiver count with both arms populated",
        )

    treated_idx = np.concatenate(all_treated)
    control_idx = np.concatenate(all_control)
    effect = float(np.mean(donor_effects))
    ci_low, ci_high = _bootstrap_ci(score[treated_idx], score[control_idx], rng)

    # Structure-preserving null: the contact label is permuted inside strata of
    # local density, within one donor. The donor term keeps cells from the same
    # individual from being treated as independent, which is the
    # pseudo-replication that inflates the false discovery rate. The density
    # term keeps local architecture fixed while the label moves; a plain label
    # permutation on a fixed graph controls abundance but not density, which is
    # how two cell types sharing a compartment score as interacting with no
    # affinity at all.
    pooled = np.concatenate([treated_idx, control_idx])
    observed_labels = np.concatenate(
        [np.ones(len(treated_idx), dtype=bool), np.zeros(len(control_idx), dtype=bool)]
    )
    pooled_donor = cohort.donor[pooled]
    if spec.null_model is NullModel.WITHIN_DONOR_DENSITY_STRATIFIED:
        density_bin = _density_strata(density_all[pooled])
        strata_key = np.char.add(np.char.add(pooled_donor, "|"), density_bin.astype(str))
        _, strata = np.unique(strata_key, return_inverse=True)
    else:
        _, strata = np.unique(pooled_donor, return_inverse=True)

    null_effects = np.empty(spec.n_permutations)
    for i in range(spec.n_permutations):
        permuted = observed_labels.copy()
        for s in np.unique(strata):
            mask = strata == s
            permuted[mask] = rng.permutation(observed_labels[mask])
        null_effects[i] = _cohens_d(score[pooled[permuted]], score[pooled[~permuted]])
    empirical_p = float((1 + np.sum(np.abs(null_effects) >= abs(effect))) / (spec.n_permutations + 1))

    signs = np.sign(donor_effects)
    majority = float(max((signs > 0).mean(), (signs < 0).mean())) if len(signs) else 0.0
    sign_consistent = bool(majority >= spec.threshold.min_donor_sign_agreement)

    return ArmResult(
        arm=arm_name,
        matrix=matrix_name,
        n_contact=int(len(treated_idx)),
        n_matched_control=int(len(control_idx)),
        effect=effect,
        effect_ci_low=ci_low,
        effect_ci_high=ci_high,
        empirical_p=empirical_p,
        n_donors_contributing=len(donor_effects),
        donor_sign_agreement=majority,
        donor_sign_consistent=sign_consistent,
        notes=(
            f"mean of {len(donor_effects)} within-donor matched contrasts; "
            f"{majority:.0%} of donors agree on the direction"
        ),
    )


def _neighbour_subtracted(cohort: Cohort, spec: SpatialTestSpec) -> np.ndarray:
    """A crude decontamination: remove the estimated neighbour contribution.

    This stands in for a method such as SPLIT or CellDot. It is not as good as
    either, and it is here so that the decontamination arm is a real arm rather
    than a promise. The estimate is the mean of a cell's k nearest neighbours'
    profiles, scaled by the spillover index measured on the cohort.
    """
    from scipy.spatial import cKDTree

    tree = cKDTree(cohort.coords)
    _, idx = tree.query(cohort.coords, k=cohort.config.k_neighbours + 1)
    neighbour_mean = cohort.counts[np.asarray(idx)[:, 1:]].mean(axis=1)
    alpha = _spillover_index(cohort)
    cleaned = np.clip(cohort.counts - alpha * neighbour_mean, 0.0, None)
    return cleaned


def _spillover_index(cohort: Cohort) -> float:
    """Share of a cell's whole-cell counts attributable to its neighbours.

    Estimated from genes that a cell type does not express: in a cell type where
    the ligand should be absent, whatever is observed came from somewhere else.
    """
    lig = cohort.gene_index("SPP1")
    non_senders = cohort.cell_type != "SPP1_Macrophage"
    senders = ~non_senders
    if not senders.any() or not non_senders.any():
        return 0.0
    bleed = cohort.counts[non_senders, lig].mean()
    source = cohort.counts[senders, lig].mean()
    if source <= 0:
        return 0.0
    return float(np.clip(bleed / source, 0.0, 0.9))


# --------------------------------------------------------------------------
# Moran's I against a composition-matched null
# --------------------------------------------------------------------------


def _morans_i(
    coords: np.ndarray, values: np.ndarray, k: int, rng: np.random.Generator, strata: np.ndarray, n_perm: int
) -> MoranResult:
    from scipy.spatial import cKDTree

    tree = cKDTree(coords)
    _, idx = tree.query(coords, k=k + 1)
    neigh = np.asarray(idx)[:, 1:]

    def moran(v: np.ndarray) -> float:
        z = v - v.mean()
        denom = np.sum(z**2)
        if denom == 0:
            return 0.0
        num = np.sum(z[:, None] * z[neigh])
        return float(len(v) / (len(v) * k) * num / denom)

    observed = moran(values)
    # The null permutes the score inside cell-type by niche strata, so the
    # spatial clustering of the cell types themselves is held fixed. A gene that
    # merely marks a spatially clustered cell type therefore cannot score.
    null = np.empty(n_perm)
    for i in range(n_perm):
        permuted = values.copy()
        for s in np.unique(strata):
            mask = strata == s
            permuted[mask] = rng.permutation(values[mask])
        null[i] = moran(permuted)
    p = float((1 + np.sum(null >= observed)) / (n_perm + 1))
    sd = null.std() or 1.0
    return MoranResult(
        moran_i=observed,
        moran_i_z=float((observed - null.mean()) / sd),
        empirical_p=p,
        null_model="permutation within cell-type by niche strata",
        exceeds_composition_matched_null=bool(p <= 0.05),
    )


# --------------------------------------------------------------------------
# The public entry point
# --------------------------------------------------------------------------


def run_spatial_test(cohort: Cohort, spec: SpatialTestSpec) -> SpatialTestResult:
    """Execute a sealed specification against a cohort and return typed results."""
    assert_sealed(spec)
    rng = np.random.default_rng(spec.random_seed)

    whole = _normalise(cohort.counts)

    # Gene filtering, done within the receiver cell type as the best practices
    # book recommends, before anything is scored.
    receiver_rows_all = np.where(cohort.cell_type == spec.receiver.cell_type)[0]
    keep = eligible_genes(
        cohort.counts,
        receiver_rows_all,
        spec.gene_filter.min_prop_cells_detected,
        spec.gene_filter.min_total_count,
    )
    sig_idx = [
        cohort.gene_index(g)
        for g in spec.outcome.signature
        if g in cohort.genes and keep[cohort.gene_index(g)]
    ]
    dropped_sig = [
        g for g in spec.outcome.signature if g not in cohort.genes or not keep[cohort.gene_index(g)]
    ]
    if not sig_idx:
        raise ValueError(
            f"No signature gene in {spec.outcome.signature} is both on the panel and above the "
            "pre-registered detection floor in the receiver cell type."
        )
    score = scaled_rank_score(whole, sig_idx)

    primary = _contact_contrast(cohort, spec, whole, "primary", "whole_cell", rng, sig_idx)

    if dropped_sig:
        primary.notes += (
            f"; {len(dropped_sig)} signature gene(s) fell below the detection floor in "
            f"{spec.receiver.cell_type}: {', '.join(dropped_sig)}"
        )

    # Segmentation spillover is assumed corrected upstream, before ingestion, as
    # docs/architecture.md states. The arms run only when the sealed
    # specification pre-registers them; with them off, nothing here gates.
    arms = [primary]
    if spec.test_segmentation_spillover:
        nucleus = _normalise(cohort.nucleus_counts)
        decontaminated = _normalise(_neighbour_subtracted(cohort, spec))
        nucleus_arm = _contact_contrast(
            cohort, spec, nucleus, "spillover_sensitivity", "nucleus_only", rng, sig_idx
        )
        decon_arm = _contact_contrast(
            cohort, spec, decontaminated, "decontamination", "neighbour_subtracted", rng, sig_idx
        )
        arms += [nucleus_arm, decon_arm]

        def _retention(arm_effect: float) -> float:
            """Share of the whole-cell effect retained, in the same direction.

            A ratio of two negative numbers is positive, so the sign is checked
            before the ratio is taken: an arm that reverses direction retains
            nothing, however large it is.
            """
            if primary.effect <= 0 or arm_effect <= 0:
                return 0.0
            return arm_effect / primary.effect

        nuc_ret = _retention(nucleus_arm.effect)
        dec_ret = _retention(decon_arm.effect)
        spillover = SpilloverResult(
            tested=True,
            whole_cell_effect=primary.effect,
            nucleus_only_effect=nucleus_arm.effect,
            decontaminated_effect=decon_arm.effect,
            nucleus_only_retention=float(nuc_ret),
            decontaminated_retention=float(dec_ret),
            spillover_index=_spillover_index(cohort),
            survives_spillover_gate=bool(
                decon_arm.effect >= spec.threshold.effect_min
                and dec_ret >= spec.threshold.spillover_retention_min
                and decon_arm.empirical_p <= spec.threshold.p_max
            ),
            verdict_reason=(
                f"the decontaminated arm retains {dec_ret:.0%} of the whole-cell effect at p="
                f"{decon_arm.empirical_p:.4f}; the nucleus-only arm retains {nuc_ret:.0%}, which "
                "is a sensitivity check rather than the deciding one, because nucleus-only "
                "analysis halves contact-dependent spillover without removing it"
            ),
        )
    else:
        spillover = SpilloverResult(
            tested=False,
            whole_cell_effect=primary.effect,
            survives_spillover_gate=True,
            verdict_reason=(
                "segmentation spillover was not tested: the scope assumption is that imaging "
                "artefacts were corrected upstream, before ingestion"
            ),
        )

    # Niche-level quantities, which are the ones the composition confound inflates.
    in_niche = cohort.niche == spec.niche
    niche_mean = float(score[in_niche].mean())
    rest_mean = float(score[~in_niche].mean())
    log2fc = float(np.log2(max(niche_mean, 1e-9) / max(rest_mean, 1e-9)))

    receiver_mask = cohort.cell_type == spec.receiver.cell_type
    intrinsic_in = score[receiver_mask & in_niche]
    intrinsic_out = score[receiver_mask & ~in_niche]
    intrinsic_effect = _cohens_d(intrinsic_in, intrinsic_out)

    # Permute the niche label within donor, preserving per-donor niche sizes.
    null_int = np.empty(spec.n_permutations)
    receiver_rows = np.where(receiver_mask)[0]
    r_niche = cohort.niche[receiver_rows]
    r_donor = cohort.donor[receiver_rows]
    r_score = score[receiver_rows]
    for i in range(spec.n_permutations):
        permuted = r_niche.copy()
        for donor in np.unique(r_donor):
            mask = r_donor == donor
            permuted[mask] = rng.permutation(r_niche[mask])
        sel = permuted == spec.niche
        null_int[i] = _cohens_d(r_score[sel], r_score[~sel])
    intrinsic_p = float(
        (1 + np.sum(np.abs(null_int) >= abs(intrinsic_effect))) / (spec.n_permutations + 1)
    )

    composition = _composition_analysis(cohort, spec, score, primary, log2fc, rng)

    strata_key = np.char.add(np.char.add(cohort.cell_type, "|"), cohort.niche)
    _, strata = np.unique(strata_key, return_inverse=True)
    moran = _morans_i(
        cohort.coords, score, cohort.config.k_neighbours, rng, strata, min(spec.n_permutations, 199)
    )

    if spec.test_progression_association:
        progression = _progression_analysis(cohort, spec, score)
    else:
        progression = ProgressionResult(
            tested=False,
            covariate=spec.covariate,
            not_tested_reason=(
                "the specification pre-registers no progression test: this dataset has no "
                "progression axis, and deriving one from the data would make the gate a "
                "composition test in disguise"
            ),
        )

    gates_passed: list[str] = []
    gates_failed: list[str] = []

    def gate(name: str, ok: bool) -> None:
        (gates_passed if ok else gates_failed).append(name)

    gate(
        "contact_effect",
        primary.effect >= spec.threshold.effect_min and primary.empirical_p <= spec.threshold.p_max,
    )
    if spillover.tested:
        gate("segmentation_spillover", spillover.survives_spillover_gate)
    gate("composition_confound", composition.intrinsic_signal_persists_after_conditioning)
    gate("spatial_autocorrelation", moran.exceeds_composition_matched_null)
    if progression.tested:
        gate(
            "progression_association",
            progression.lodo_sign_consistent
            and abs(progression.lodo_min_rho) >= spec.threshold.lodo_min_abs_rho,
        )
    gate("donor_sign_consistency", primary.donor_sign_consistent)

    hard_gates = {"composition_confound"}
    if spillover.tested:
        hard_gates.add("segmentation_spillover")
    if hard_gates & set(gates_failed):
        verdict = "REFUTED"
        reason = (
            "refuted on a hard gate: "
            + ", ".join(sorted(hard_gates & set(gates_failed)))
            + ". "
            + composition.verdict_reason
        )
    elif not gates_failed:
        verdict = "SUPPORTED"
        reason = (
            f"every gate passed. The contact-conditioned effect is {primary.effect:.2f} at p="
            f"{primary.empirical_p:.4f}, and it persists in matched receiver cells at fixed "
            "composition." + (" It also survives decontamination." if spillover.tested else "")
        )
    else:
        verdict = "WEAK"
        reason = "the hard gates passed but " + ", ".join(gates_failed) + " did not."

    return SpatialTestResult(
        spec_sha256=spec.canonical_sha256,
        programme_name=spec.programme_name,
        niche=spec.niche,
        dataset_id=cohort.dataset_id,
        dataset_sha256=cohort.checksum(),
        n_cells=cohort.n_cells,
        n_donors=cohort.n_donors,
        arms=arms,
        composition=composition,
        spillover=spillover,
        moran=moran,
        progression=progression,
        target_niche_vs_rest_log2fc=log2fc,
        receiver_intrinsic_niche_de_effect=intrinsic_effect,
        receiver_intrinsic_empirical_p=intrinsic_p,
        gates_passed=gates_passed,
        gates_failed=gates_failed,
        overall_spatial_verdict=verdict,  # type: ignore[arg-type]
        verdict_reason=reason,
    )


def _dirichlet_multinomial_lfc(
    counts_by_donor: np.ndarray,
    cell_types: list[str],
    stages: np.ndarray,
    target: str,
    reference: str,
    n_draws: int,
    credible_mass: float,
    rng: np.random.Generator,
) -> tuple[float, float, float, bool]:
    """Log2 fold change of one cell type against a reference, per unit covariate.

    Proportions sum to one, so a univariate test on a raw proportion reports the
    fall induced in every other type as though it were an effect of its own. The
    model therefore works on the log ratio to a reference cell type named in the
    specification, which is the reference point a compositional model needs for a
    unique solution. Uncertainty comes from a Dirichlet posterior over each
    donor's composition, which is what keeps the interval honest when there are
    only a handful of donors.

    Returns the slope, its credible interval and whether the interval excludes
    zero.
    """
    t_i = cell_types.index(target)
    r_i = cell_types.index(reference)
    n_donors = counts_by_donor.shape[0]
    if n_donors < 3:
        return 0.0, 0.0, 0.0, False

    slopes = np.empty(n_draws)
    alpha = counts_by_donor + 0.5  # Jeffreys prior on each donor's composition
    for d in range(n_draws):
        draw = np.empty(n_donors)
        for i in range(n_donors):
            p = rng.dirichlet(alpha[i])
            draw[i] = np.log2(p[t_i] / p[r_i])
        # Ordinary least squares slope of the log ratio on the covariate.
        x = stages - stages.mean()
        denom = float((x**2).sum())
        slopes[d] = float((x * (draw - draw.mean())).sum() / denom) if denom else 0.0

    lo = float(np.percentile(slopes, (1 - credible_mass) / 2 * 100))
    hi = float(np.percentile(slopes, (1 + credible_mass) / 2 * 100))
    return float(slopes.mean()), lo, hi, bool(lo > 0 or hi < 0)


def _composition_analysis(
    cohort: Cohort,
    spec: SpatialTestSpec,
    score: np.ndarray,
    primary: ArmResult,
    niche_log2fc: float,
    rng: np.random.Generator,
) -> CompositionResult:
    """Separate a within-cell-type state change from a shift in who is present."""
    donors = sorted(cohort.donor_stage)
    stages = np.array([cohort.donor_stage[d] for d in donors], dtype=float)
    cell_types = sorted(set(cohort.cell_type.tolist()))

    counts_by_donor = np.zeros((len(donors), len(cell_types)))
    sender_frac: list[float] = []
    niche_score: list[float] = []
    for i, donor in enumerate(donors):
        mask = (cohort.donor == donor) & (cohort.niche == spec.niche)
        n = int(mask.sum())
        for j, ct in enumerate(cell_types):
            counts_by_donor[i, j] = float((cohort.cell_type[mask] == ct).sum())
        sender_frac.append(float(counts_by_donor[i, cell_types.index(spec.sender.cell_type)] / n) if n else 0.0)
        niche_score.append(float(score[mask].mean()) if n else 0.0)

    reference = spec.composition.reference_cell_type
    if reference not in cell_types:
        raise ValueError(
            f"Reference cell type {reference!r} named in the specification is not in the cohort."
        )

    s_lfc, s_lo, s_hi, s_credible = _dirichlet_multinomial_lfc(
        counts_by_donor,
        cell_types,
        stages,
        spec.sender.cell_type,
        reference,
        spec.composition.n_posterior_draws,
        spec.composition.credible_mass,
        rng,
    )
    r_lfc, r_lo, r_hi, r_credible = _dirichlet_multinomial_lfc(
        counts_by_donor,
        cell_types,
        stages,
        spec.receiver.cell_type,
        reference,
        spec.composition.n_posterior_draws,
        spec.composition.credible_mass,
        rng,
    )

    # How much of the niche-level programme score is explained by composition
    # alone: the squared correlation between the niche score and the sender
    # fraction across donors.
    comp_rho, _ = _spearman(np.array(sender_frac), np.array(niche_score))
    var_explained = float(comp_rho**2)

    persists = bool(
        primary.effect >= spec.threshold.effect_min
        and primary.empirical_p <= spec.threshold.p_max
        and primary.n_donors_contributing >= 3
    )

    abundance_phrase = (
        f"the {spec.sender.cell_type} fraction changes by log2 {s_lfc:+.2f} per unit of the "
        f"covariate against {reference} ({spec.composition.credible_mass:.0%} CI {s_lo:+.2f} to "
        f"{s_hi:+.2f})"
    )

    if persists:
        reason = (
            f"The niche-level signal is log2 {niche_log2fc:.2f} and {abundance_phrase}, explaining "
            f"{var_explained:.0%} of the "
            "niche-level score across donors. The signal nevertheless persists between contacting "
            f"and matched non-contacting {spec.receiver.cell_type} cells in the same donor and "
            f"niche (effect {primary.effect:.2f}, p={primary.empirical_p:.4f}), so this is a change "
            "in how the cell uses the programme and not only a change in which cells are present."
        )
    else:
        reason = (
            f"The niche-level signal is log2 {niche_log2fc:.2f}, but it does not survive the "
            f"contrast between contacting and matched non-contacting {spec.receiver.cell_type} "
            f"cells (effect {primary.effect:.2f}, p={primary.empirical_p:.4f}). Meanwhile "
            f"{abundance_phrase}, and composition explains {var_explained:.0%} of the "
            "niche-level score, so the claim is demoted from a change in programme usage to a "
            "change in niche composition."
        )

    return CompositionResult(
        reference_cell_type=reference,
        sender_log2_fold_change=s_lfc,
        sender_ci_low=s_lo,
        sender_ci_high=s_hi,
        sender_shift_credible=s_credible,
        receiver_log2_fold_change=r_lfc,
        receiver_ci_low=r_lo,
        receiver_ci_high=r_hi,
        receiver_shift_credible=r_credible,
        niche_level_effect=niche_log2fc,
        matched_within_cell_type_effect=primary.effect,
        variance_explained_by_composition=var_explained,
        intrinsic_signal_persists_after_conditioning=persists,
        verdict_reason=reason,
    )


def _progression_analysis(
    cohort: Cohort, spec: SpatialTestSpec, score: np.ndarray
) -> ProgressionResult:
    """Per-donor pseudobulk against the covariate, with leave-one-donor-out.

    One value per donor, not one per cell. Cells from the same individual are
    not independent, and testing thousands of them as though they were is the
    pseudo-replication that inflates significance enormously. Donors that do not
    clear the pre-registered cell and depth floors are dropped and counted.
    """
    donors = sorted(cohort.donor_stage)
    stages: list[float] = []
    values: list[float] = []
    dropped = 0
    for donor in donors:
        mask = (
            (cohort.donor == donor)
            & (cohort.niche == spec.niche)
            & (cohort.cell_type == spec.receiver.cell_type)
        )
        n_cells = int(mask.sum())
        total_counts = int(cohort.counts[mask].sum())
        if (
            n_cells < max(spec.pseudobulk.min_cells_per_sample, spec.receiver.n_min_per_donor)
            or total_counts < spec.pseudobulk.min_total_counts_per_sample
        ):
            dropped += 1
            continue
        stages.append(float(cohort.donor_stage[donor]))
        values.append(float(score[mask].mean()))

    x, y = np.array(stages), np.array(values)
    rho, p = _spearman(x, y)

    lodo: list[float] = []
    for i in range(len(x)):
        keep = np.ones(len(x), dtype=bool)
        keep[i] = False
        r, _ = _spearman(x[keep], y[keep])
        lodo.append(r)
    lodo_arr = np.array(lodo) if lodo else np.array([0.0])
    sign_consistent = bool(np.all(np.sign(lodo_arr) == np.sign(rho)) and rho != 0)

    # Donor is confounded with stage when any stage bin rests on one donor.
    counts: dict[float, int] = {}
    for s in x:
        counts[s] = counts.get(s, 0) + 1
    confounded = bool(counts and min(counts.values()) < 2)

    return ProgressionResult(
        covariate=spec.covariate,
        n_donors=len(x),
        n_donors_dropped_by_floor=dropped,
        pseudobulk_spearman_rho=rho,
        pseudobulk_p_value=p,
        lodo_sign_consistent=sign_consistent,
        lodo_min_rho=float(lodo_arr[np.argmin(np.abs(lodo_arr))]),
        donor_stage_confounding_flag=confounded,
    )
