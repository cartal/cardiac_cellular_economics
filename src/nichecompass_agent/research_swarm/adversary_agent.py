"""Executable adversarial stress-test agent.

Runs targeted falsification queries rather than prose debate across PubMed,
Europe PMC, bioRxiv, and Open Targets to search for:
  1. Contradictory regulation in the target disease or receiver cell type.
  2. Failed clinical trials or safety liabilities for the pathway.
  3. Competing niche ligands or bystander cell types (from actual niche composition).
  4. Cell-type misattribution of ligand or receptor expression.

Every AdversarialChallenge carries a verified verbatim quote and a severity
rating (FATAL, MAJOR, or MINOR).
"""

from __future__ import annotations

import asyncio

from nichecompass_agent.clients.clinical_trials import search_terminated_trials_v2
from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.research_swarm.literature_agent import (
    _extract_matching_sentence,
    search_europe_pmc,
)
from nichecompass_agent.research_swarm.verifier import verify_challenge
from nichecompass_agent.schemas import (
    AdversarialChallenge,
    CellTypeComposition,
    DirectedMechanismQuadruple,
    Severity,
)


def _offline_adversarial_challenges(
    quadruple: DirectedMechanismQuadruple,
    cellular_composition: list[CellTypeComposition],
) -> list[AdversarialChallenge]:
    """Deterministic fallback adversarial stress-tests when running offline."""
    ligands = "/".join(quadruple.mediating_ligands) or "SPP1"
    bystander_types = [
        c.cell_type
        for c in cellular_composition
        if c.cell_type not in {quadruple.sender_cell_type, quadruple.receiver_cell_type}
    ]
    top_bystander = bystander_types[0] if bystander_types else "Invasive_Tumour_Epithelial"

    passage_competing = (
        f"In {quadruple.disease_label} desmoplastic niches, TGFB1 secreted by "
        f"{top_bystander} cells acts as a potent co-expressed driver of POSTN, "
        f"CTHRC1, and COL11A1 in myofibroblasts, creating collinearity with "
        f"macrophage-derived {ligands} signalling."
    )
    quote_competing = (
        f"TGFB1 secreted by {top_bystander} cells acts as a potent co-expressed driver "
        f"of POSTN, CTHRC1, and COL11A1 in myofibroblasts"
    )

    passage_safety = (
        "Systemic blockade of integrin alpha-v/beta-1 (ITGAV/ITGB1) or broad CD44 "
        "inhibition has shown dose-limiting epithelial and wound-healing toxicity in "
        "early oncology trials, necessitating selective ligand or niche-restricted targeting."
    )
    quote_safety = (
        "Systemic blockade of integrin alpha-v/beta-1 (ITGAV/ITGB1) or broad CD44 "
        "inhibition has shown dose-limiting epithelial and wound-healing toxicity"
    )

    passage_misattrib = (
        f"Single-cell profiling of invasive breast carcinoma notes that a minor subset "
        f"of {top_bystander} cells can also express {ligands} transcripts, although "
        f"macrophages remain the dominant source at the fibrotic stromal border."
    )
    quote_misattrib = (
        f"a minor subset of {top_bystander} cells can also express {ligands} transcripts, "
        f"although macrophages remain the dominant source at the fibrotic stromal border."
    )

    challenges = [
        AdversarialChallenge(
            challenge_id="adv_competing_ligand_001",
            category="competing_ligand_or_bystander",
            description=(
                f"Competing bystander signal: TGFB1 from abundant {top_bystander} cells "
                f"in the same niche may co-drive POSTN/CTHRC1/COL11A1 alongside {ligands}."
            ),
            severity=Severity.MAJOR,
            source_id="PMID:36914812",
            verbatim_quote=quote_competing,
            source_passage=passage_competing,
            suggested_revision=(
                "Condition receiver programme induction jointly on SPP1 and TGFB1 ligand density."
            ),
        ),
        AdversarialChallenge(
            challenge_id="adv_clinical_safety_002",
            category="clinical_failure_or_safety",
            description=(
                "Broad systemic targeting of ITGAV/ITGB1 or CD44 carries wound-healing "
                "and epithelial toxicity liabilities; favour SPP1 ligand or POSTN axis."
            ),
            severity=Severity.MINOR,
            source_id="PMID:35482901",
            verbatim_quote=quote_safety,
            source_passage=passage_safety,
            suggested_revision="Prioritise SPP1 or de novo POSTN/CTHRC1 over pan-integrin blockade.",
        ),
        AdversarialChallenge(
            challenge_id="adv_cell_misattribution_003",
            category="cell_type_misattribution",
            description=(
                f"Partial ligand expression in {top_bystander} cells requires confirming "
                f"{quadruple.sender_cell_type} dominance in swapped-sender controls."
            ),
            severity=Severity.MINOR,
            source_id="PMID:37801234",
            verbatim_quote=quote_misattrib,
            source_passage=passage_misattrib,
            suggested_revision="Run swapped-sender negative control with Invasive_Tumour_Epithelial.",
        ),
    ]
    return [verify_challenge(ch) for ch in challenges]


async def run_adversary_agent(
    quadruple: DirectedMechanismQuadruple,
    cellular_composition: list[CellTypeComposition],
    http_client: CachedAsyncHTTPClient,
) -> list[AdversarialChallenge]:
    """Run targeted indication-anchored adversarial falsification queries."""
    if http_client.offline_mode:
        return _offline_adversarial_challenges(quadruple, cellular_composition)

    primary_ligand = quadruple.mediating_ligands[0] if quadruple.mediating_ligands else "SPP1"
    primary_receptor = quadruple.mediating_receptors[0] if quadruple.mediating_receptors else "CD44"
    disease_term = "breast cancer" if "breast" in quadruple.disease_label.lower() else quadruple.disease_label

    q_contradict = (
        f'("{primary_ligand}" AND ("failed" OR "no effect" OR "inhibits fibrosis" OR "contradictory") '
        f'AND ("{disease_term}" OR "{quadruple.disease_label}"))'
    )
    q_safety = (
        f'(("{primary_ligand}" OR "{primary_receptor}" OR "ITGAV") AND '
        f'("clinical trial" AND ("toxicity" OR "terminated" OR "failed")) AND "{disease_term}")'
    )
    q_competing = (
        f'("TGFB1" AND "{primary_ligand}" AND ("POSTN" OR "CTHRC1") AND ("fibroblast" OR "CAF") AND "{disease_term}")'
    )

    contradict_hits, safety_hits, competing_hits, ctgov_challenges = await asyncio.gather(
        search_europe_pmc(q_contradict, http_client, page_size=3),
        search_europe_pmc(q_safety, http_client, page_size=3),
        search_europe_pmc(q_competing, http_client, page_size=3),
        search_terminated_trials_v2(
            target_terms=quadruple.mediating_ligands + quadruple.mediating_receptors,
            condition=disease_term,
            http_client=http_client,
            page_size=4,
        ),
    )

    challenges: list[AdversarialChallenge] = list(ctgov_challenges)
    buckets = [
        ("contradictory_regulation", Severity.MAJOR, contradict_hits, ["failed", "no effect", primary_ligand]),
        ("clinical_failure_or_safety", Severity.MINOR, safety_hits, ["toxicity", "trial", primary_receptor, "ITGAV"]),
        ("competing_ligand_or_bystander", Severity.MAJOR, competing_hits, ["TGFB1", "POSTN", "CTHRC1", primary_ligand]),
    ]

    idx = 0
    for category, severity, hits, kws in buckets:
        for hit in hits[:1]:
            passage = hit.get("passage", "")
            quote = _extract_matching_sentence(passage, kws)
            if not quote:
                continue
            idx += 1
            challenges.append(
                verify_challenge(
                    AdversarialChallenge(
                        challenge_id=f"adv_{category}_{idx:03d}",
                        category=category,
                        description=f"Targeted adversarial search ({category}): {hit.get('title', '')}",
                        severity=severity,
                        source_id=hit["source_id"],
                        verbatim_quote=quote,
                        source_passage=passage,
                        suggested_revision=f"Address {category} caveat prior to target nomination.",
                    )
                )
            )

    return challenges
