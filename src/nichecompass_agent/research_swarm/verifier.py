"""Deterministic verbatim-quote substring verifier.

Ensures that every literature claim or adversarial challenge carries a
verbatim_quote that appears as an exact contiguous substring in its retrieved
source passage (after whitespace normalisation). Paraphrased or fabricated
quotes are flagged as verified_substring=False and can be rejected cleanly.
"""

from __future__ import annotations

import re

from nichecompass_agent.schemas import AdversarialChallenge, EvidenceClaim


def _normalise_whitespace(text: str) -> str:
    """Collapse consecutive whitespace characters into single spaces and strip ends."""
    return re.sub(r"\s+", " ", text).strip()


def verify_verbatim_substring(quote: str, source_passage: str) -> bool:
    """Return True if quote appears verbatim inside source_passage."""
    clean_quote = _normalise_whitespace(quote)
    clean_passage = _normalise_whitespace(source_passage)
    if not clean_quote or not clean_passage:
        return False
    return clean_quote in clean_passage


def verify_claim(claim: EvidenceClaim) -> EvidenceClaim:
    """Verify an EvidenceClaim verbatim quote against its source passage."""
    claim.verified_substring = verify_verbatim_substring(
        quote=claim.verbatim_quote,
        source_passage=claim.source_passage,
    )
    return claim


def verify_challenge(challenge: AdversarialChallenge) -> AdversarialChallenge:
    """Verify an AdversarialChallenge verbatim quote against its source passage."""
    challenge.verified_substring = verify_verbatim_substring(
        quote=challenge.verbatim_quote,
        source_passage=challenge.source_passage,
    )
    return challenge


def filter_verified_claims(
    claims: list[EvidenceClaim],
    drop_unverified: bool = False,
) -> list[EvidenceClaim]:
    """Run deterministic verification across all claims and optionally filter."""
    verified = [verify_claim(c) for c in claims]
    if drop_unverified:
        return [c for c in verified if c.verified_substring]
    return verified
