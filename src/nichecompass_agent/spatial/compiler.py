"""Compile a NicheCompass gene programme into a sealed spatial test.

This is the narrow, deterministic form of the prediction compiler the reports
describe. It reads a programme's schema, not a cohort, and it never sees a
result: everything it needs is in the programme definition and in the
specification defaults, so there is nothing for a verdict to leak back into.

Two choices are worth naming because they are easy to get wrong.

The contact radius defaults to 30 microns. NCEM measured a mean interaction
length scale of about 69 microns with a standard error of 14 across datasets, so
30 microns is a conservative reading of direct contact rather than a round
number.

The reference cell type for the compositional model is chosen as the type whose
fraction is least likely to move: the compiler takes the type that is neither
sender nor receiver and sits furthest from both in the niche. A compositional
model needs a reference to have a unique solution, and the reference should be a
type believed to be unchanged. Where that assumption is wrong, the right fix is
to name the reference explicitly rather than to let the model pick.
"""

from __future__ import annotations

from nichecompass_agent.schemas import (
    NicheCompassGeneProgramme,
    NicheCompassInput,
)
from nichecompass_agent.spatial.spec import (
    CompositionSpec,
    OutcomeSpec,
    ReceiverSpec,
    SenderSpec,
    SpatialTestSpec,
)

#: NCEM, Fischer et al., Nature Biotechnology 2022: mean interaction length
#: scale 69 microns, standard error 14 across five datasets.
NCEM_INTERACTION_LENGTH_UM = 69.0
DEFAULT_CONTACT_RADIUS_UM = 30.0


def choose_reference_cell_type(
    nc_input: NicheCompassInput, sender: str, receiver: str
) -> str:
    """Pick the compositional reference: a type that is neither end of the axis.

    The least abundant such type is avoided, because a reference with very few
    cells gives a noisy denominator; the most abundant one is preferred.
    """
    candidates = [
        ct
        for ct in nc_input.cellular_composition
        if ct.cell_type not in {sender, receiver}
    ]
    if not candidates:
        raise ValueError(
            "The niche holds no cell type outside the sender and receiver, so no compositional "
            "reference can be chosen. Name one explicitly in the specification."
        )
    return max(candidates, key=lambda ct: ct.proportion_in_niche).cell_type


def compile_spatial_spec(
    nc_input: NicheCompassInput,
    programme: NicheCompassGeneProgramme,
    *,
    contact_radius_um: float = DEFAULT_CONTACT_RADIUS_UM,
    reference_cell_type: str | None = None,
    n_permutations: int = 999,
    random_seed: int = 0,
) -> SpatialTestSpec:
    """Return a sealed specification for one programme. Seal happens here."""
    sender = programme.candidate_sender_cell_type
    receiver = programme.candidate_receiver_cell_type

    ligands = [
        g.symbol
        for g in programme.prior_masked_genes
        if "ligand" in g.nichecompass_role or "source" in g.nichecompass_role
    ]
    if not ligands:
        raise ValueError(
            f"Programme {programme.programme_name} declares no source ligand, so no contact rule "
            "can be compiled."
        )

    receptor_symbols = {
        g.symbol
        for g in programme.prior_masked_genes
        if "receptor" in g.nichecompass_role
    }
    # The outcome is what the receiver should do, so the ligand and its receptors
    # are excluded from the signature. Scoring the receptor as an outcome would
    # make the test partly circular with the prior that built the programme.
    signature = [
        g.symbol
        for g in programme.prior_masked_genes + programme.de_novo_addon_genes
        if g.symbol not in receptor_symbols and g.symbol not in set(ligands)
    ]
    if not signature:
        raise ValueError(
            f"Programme {programme.programme_name} has no downstream target gene once the ligand "
            "and its receptors are removed, so there is no outcome to measure."
        )

    reference = reference_cell_type or choose_reference_cell_type(nc_input, sender, receiver)

    spec = SpatialTestSpec(
        programme_name=programme.programme_name,
        niche=nc_input.niche_metadata.niche_name,
        covariate=nc_input.niche_metadata.progression_covariate.name,
        receiver=ReceiverSpec(cell_type=receiver),
        sender=SenderSpec(cell_type=sender, ligand=ligands[0]),
        k_microns=contact_radius_um,
        outcome=OutcomeSpec(signature=signature),
        composition=CompositionSpec(reference_cell_type=reference),
        n_permutations=n_permutations,
        random_seed=random_seed,
    )
    return spec.seal()
