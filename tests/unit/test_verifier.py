"""Unit tests for the deterministic verbatim-quote substring verifier."""

from __future__ import annotations

from nichecompass_agent.research_swarm.verifier import (
    filter_verified_claims,
    verify_claim,
    verify_verbatim_substring,
)
from nichecompass_agent.schemas import EvidenceClaim


def test_verbatim_quote_passes_exact_and_whitespace_normalised_match() -> None:
    passage = (
        "Macrophage-derived SPP1 engages CD44 and integrin alpha-v/beta-1 on "
        "adjacent myofibroblasts, sustaining a fibrotic transcriptional programme."
    )
    quote = "SPP1 engages CD44 and   integrin alpha-v/beta-1 on adjacent myofibroblasts"
    assert verify_verbatim_substring(quote, passage) is True


def test_hallucinated_paraphrased_quote_is_caught_and_rejected() -> None:
    passage = (
        "Macrophage-derived SPP1 engages CD44 and integrin alpha-v/beta-1 on "
        "adjacent myofibroblasts, sustaining a fibrotic transcriptional programme."
    )
    hallucinated = EvidenceClaim(
        claim_id="synthetic_hallucination_001",
        source_type="pubmed",
        source_id="PMID:99999999",
        claim_text="Synthetic paraphrased claim.",
        verbatim_quote="SPP1 directly binds EGFR to activate myofibroblasts in lung tissue",
        source_passage=passage,
    )
    checked = verify_claim(hallucinated)
    assert checked.verified_substring is False

    filtered = filter_verified_claims([checked], drop_unverified=True)
    assert filtered == []
