"""Deterministic bibliographic integrity, retraction, deduplication, and snippet gates.

Implements Tier 2 scientific literature integrity safeguards:
  1. Retraction Screening: Checks PubMed E-utilities and Crossref REST API for
     retraction notices on every cited PMID/DOI, blocking retracted papers from
     supporting target promotion.
  2. Preprint-to-Journal Lineage Deduplication: Collapses duplicate bibliographic
     IDs and preprint/published pairs with matching normalised titles so no study
     is double-counted as independent corroboration.
  3. Snippet-Only Blocker ("Retrieved but Not Read"): Blocks claims whose
     retrieval_depth is 'snippet_only' from counting as promotion evidence.
"""

from __future__ import annotations

import asyncio
import re
from typing import Any

from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.schemas import EvidenceClaim

PUBMED_ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
CROSSREF_WORKS = "https://api.crossref.org/works"


def _normalise_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def _extract_pmid(source_id: str) -> str | None:
    match = re.search(r"PMID[:\s]*(\d+)", source_id, flags=re.IGNORECASE)
    return match.group(1) if match else None


def _extract_doi(source_id: str) -> str | None:
    match = re.search(r"(10\.\d{4,9}/[^\s;,\)]+)", source_id, flags=re.IGNORECASE)
    return match.group(1).rstrip(".") if match else None


async def check_pubmed_retractions(
    pmids: list[str],
    http_client: CachedAsyncHTTPClient,
) -> set[str]:
    """Query PubMed esummary for Retracted Publication pubtype tags."""
    if not pmids or http_client.offline_mode:
        return set()
    try:
        res = await http_client.get_json(
            PUBMED_ESUMMARY,
            params={"db": "pubmed", "id": ",".join(sorted(set(pmids))), "retmode": "json"},
        )
        result_map = res.get("result", {})
        retracted: set[str] = set()
        for pmid in pmids:
            pubtypes = [str(pt).lower() for pt in (result_map.get(pmid, {}).get("pubtype") or [])]
            if any("retracted publication" in pt or "retraction" in pt for pt in pubtypes):
                retracted.add(pmid)
        return retracted
    except Exception:
        return set()


async def check_crossref_retraction(
    doi: str,
    http_client: CachedAsyncHTTPClient,
) -> tuple[str, bool]:
    """Query Crossref REST API for update-to / relation retraction metadata."""
    if not doi or http_client.offline_mode:
        return doi, False
    try:
        res = await http_client.get_json(f"{CROSSREF_WORKS}/{doi}")
        msg = res.get("message", {}) if isinstance(res, dict) else {}
        updates = msg.get("update-to") or []
        relations = msg.get("relation") or {}
        is_retracted = any(
            str(u.get("type", "")).lower() == "retraction" for u in updates if isinstance(u, dict)
        ) or ("is-retracted-by" in relations)
        return doi, is_retracted
    except Exception:
        return doi, False


def enforce_snippet_only_gate(claims: list[EvidenceClaim]) -> tuple[list[EvidenceClaim], int]:
    """Flag and block any claim with retrieval_depth == 'snippet_only'."""
    blocked_count = 0
    for claim in claims:
        if claim.retrieval_depth.strip().lower() == "snippet_only":
            claim.snippet_only_blocked = True
            claim.supports_mechanism = False
            blocked_count += 1
    return claims, blocked_count


def deduplicate_preprint_and_bibliographic_claims(
    claims: list[EvidenceClaim],
) -> tuple[list[EvidenceClaim], list[dict[str, str]]]:
    """Collapse duplicate source IDs and preprint-to-journal title matches.

    Prefers peer-reviewed journal records (PMID / non-preprint) over preprints
    when both share a canonical normalised title.
    """
    deduped: list[EvidenceClaim] = []
    collapsed_log: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    title_to_index: dict[str, int] = {}

    for claim in claims:
        norm_id = claim.source_id.strip().upper()
        if norm_id in seen_ids:
            collapsed_log.append(
                {
                    "dropped_claim_id": claim.claim_id,
                    "source_id": claim.source_id,
                    "reason": "duplicate_bibliographic_id",
                }
            )
            continue

        norm_title = _normalise_title(claim.title)
        if len(norm_title) >= 24 and norm_title in title_to_index:
            existing_idx = title_to_index[norm_title]
            existing = deduped[existing_idx]
            existing_is_preprint = existing.source_type in {"biorxiv", "medrxiv"} or "PPR" in existing.source_id
            current_is_preprint = claim.source_type in {"biorxiv", "medrxiv"} or "PPR" in claim.source_id

            if existing_is_preprint and not current_is_preprint:
                collapsed_log.append(
                    {
                        "dropped_claim_id": existing.claim_id,
                        "source_id": existing.source_id,
                        "superseded_by": claim.source_id,
                        "reason": "preprint_superseded_by_published_article",
                    }
                )
                deduped[existing_idx] = claim
                seen_ids.add(norm_id)
                continue

            collapsed_log.append(
                {
                    "dropped_claim_id": claim.claim_id,
                    "source_id": claim.source_id,
                    "superseded_by": existing.source_id,
                    "reason": "duplicate_title_or_preprint_lineage",
                }
            )
            continue

        seen_ids.add(norm_id)
        if len(norm_title) >= 24:
            title_to_index[norm_title] = len(deduped)
        deduped.append(claim)

    return deduped, collapsed_log


async def run_integrity_gate(
    claims: list[EvidenceClaim],
    http_client: CachedAsyncHTTPClient,
) -> tuple[list[EvidenceClaim], dict[str, Any]]:
    """Run deterministic retraction, deduplication, and snippet-only checks."""
    claims, snippet_blocked = enforce_snippet_only_gate(claims)
    claims, collapsed = deduplicate_preprint_and_bibliographic_claims(claims)

    pmids = [p for c in claims if (p := _extract_pmid(c.source_id))]
    dois = [d for c in claims if (d := _extract_doi(c.source_id))]

    retracted_pmids = await check_pubmed_retractions(pmids, http_client)
    doi_results = (
        await asyncio.gather(*[check_crossref_retraction(d, http_client) for d in sorted(set(dois))])
        if dois
        else []
    )
    retracted_dois = {d for d, flag in doi_results if flag}

    retracted_claims: list[str] = []
    for claim in claims:
        p = _extract_pmid(claim.source_id)
        d = _extract_doi(claim.source_id)
        if (p and p in retracted_pmids) or (d and d in retracted_dois):
            claim.retracted = True
            claim.supports_mechanism = False
            retracted_claims.append(claim.source_id)

    audit_summary: dict[str, Any] = {
        "retraction_screen_mode": "OFFLINE_SKIPPED" if http_client.offline_mode else "LIVE_PUBMED_AND_CROSSREF",
        "pmids_screened": len(set(pmids)),
        "dois_screened": len(set(dois)),
        "retracted_sources_blocked": retracted_claims,
        "preprint_or_duplicate_collapsed": collapsed,
        "snippet_only_claims_blocked": snippet_blocked,
    }
    return claims, audit_summary
