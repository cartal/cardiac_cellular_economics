"""Unit tests for Tier 2 integrity gates (retraction, preprint dedup, snippet block) and ClinicalTrials.gov v2."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import httpx
import pytest
import respx

from nichecompass_agent.clients.clinical_trials import (
    CT_GOV_V2_STUDIES,
    reports_safety_signal,
    search_terminated_trials_v2,
)
from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.compliance.integrity_gate import (
    CROSSREF_WORKS,
    PUBMED_ESUMMARY,
    deduplicate_preprint_and_bibliographic_claims,
    enforce_snippet_only_gate,
    run_integrity_gate,
)
from nichecompass_agent.schemas import EvidenceClaim, Severity


def _make_claim(
    claim_id: str,
    source_id: str,
    source_type: str = "pubmed",
    title: str = "Spatial stromal niches in invasive breast carcinoma",
    retrieval_depth: str = "abstract",
) -> EvidenceClaim:
    passage = "SPP1 macrophages co-localise with myofibroblasts in invasive breast carcinoma."
    return EvidenceClaim(
        claim_id=claim_id,
        source_type=source_type,
        source_id=source_id,
        title=title,
        claim_text="Test claim.",
        verbatim_quote="SPP1 macrophages co-localise with myofibroblasts",
        source_passage=passage,
        verified_substring=True,
        retrieval_depth=retrieval_depth,
        supports_mechanism=True,
    )


def test_snippet_only_gate_blocks_unread_snippets() -> None:
    c_full = _make_claim("c1", "PMID:11111111", retrieval_depth="full_text_xml")
    c_snip = _make_claim("c2", "PMID:22222222", retrieval_depth="snippet_only")

    checked, blocked = enforce_snippet_only_gate([c_full, c_snip])
    assert blocked == 1
    assert checked[0].snippet_only_blocked is False
    assert checked[0].supports_mechanism is True
    assert checked[1].snippet_only_blocked is True
    assert checked[1].supports_mechanism is False


def test_preprint_superseded_by_published_journal_article() -> None:
    title = "SPP1+ macrophages and myofibroblast CAFs shape the desmoplastic breast stroma"
    preprint = _make_claim("c_pre", "DOI:10.1101/2025.01.01.123456", source_type="biorxiv", title=title)
    published = _make_claim("c_pub", "PMID:40119001", source_type="pubmed", title=title)

    deduped, log = deduplicate_preprint_and_bibliographic_claims([preprint, published])
    assert len(deduped) == 1
    assert deduped[0].source_id == "PMID:40119001"
    assert len(log) == 1
    assert log[0]["reason"] == "preprint_superseded_by_published_article"


@pytest.mark.asyncio
async def test_retraction_gate_flags_pubmed_and_crossref_retractions(tmp_path: Path) -> None:
    client = CachedAsyncHTTPClient(cache_dir=tmp_path / "cache", offline_mode=False)
    c_retracted_pm = _make_claim("c1", "PMID:99999901", title="Retracted breast study one")
    c_retracted_cr = _make_claim("c2", "DOI:10.1000/retracted.2024", title="Retracted breast study two")
    c_clean = _make_claim("c3", "PMID:39930931", title="Clean validated breast study")

    with respx.mock(assert_all_called=False) as mock:
        mock.get(PUBMED_ESUMMARY).mock(
            return_value=httpx.Response(
                200,
                json={
                    "result": {
                        "99999901": {"pubtype": ["Journal Article", "Retracted Publication"]},
                        "39930931": {"pubtype": ["Journal Article"]},
                    }
                },
            )
        )
        mock.get(f"{CROSSREF_WORKS}/10.1000/retracted.2024").mock(
            return_value=httpx.Response(
                200,
                json={"message": {"update-to": [{"type": "retraction"}]}},
            )
        )
        claims, audit = await run_integrity_gate([c_retracted_pm, c_retracted_cr, c_clean], client)

    client.close()
    assert len(audit["retracted_sources_blocked"]) == 2
    assert claims[0].retracted is True and claims[0].supports_mechanism is False
    assert claims[1].retracted is True and claims[1].supports_mechanism is False
    assert claims[2].retracted is False and claims[2].supports_mechanism is True


@pytest.mark.asyncio
async def test_clinicaltrials_v2_parses_terminated_safety_trial(tmp_path: Path) -> None:
    client = CachedAsyncHTTPClient(cache_dir=tmp_path / "cache", offline_mode=False)
    sample_payload: dict[str, Any] = {
        "studies": [
            {
                "protocolSection": {
                    "identificationModule": {
                        "nctId": "NCT01358903",
                        "briefTitle": "Study of RO5429083 (RG7356) in Metastatic Solid Tumors",
                    },
                    "statusModule": {
                        "overallStatus": "TERMINATED",
                        "whyStopped": "Terminated due to safety toxicity and lack of clinical efficacy.",
                    },
                }
            }
        ]
    }

    with respx.mock(assert_all_called=False) as mock:
        mock.get(CT_GOV_V2_STUDIES).mock(return_value=httpx.Response(200, json=sample_payload))
        challenges = await search_terminated_trials_v2(["CD44"], "breast cancer", client)

    client.close()
    assert len(challenges) == 1
    assert challenges[0].source_id == "ClinicalTrials:NCT01358903"
    assert challenges[0].severity == Severity.CRITICAL
    assert challenges[0].verified_substring is True


@pytest.mark.parametrize(
    ("why_stopped", "expected"),
    [
        (
            "A business decision was made to discontinue further enrollment. "
            "There were no safety concerns that contributed to this decision.",
            False,
        ),
        ("Terminated due to safety toxicity and lack of clinical efficacy.", True),
        ("Stopped early after two patient deaths.", True),
        ("The sponsor stopped the study; this was not due to safety.", False),
        ("Business reasons.", False),
        ("Reason not specified in registry.", False),
        ("Funding withdrawn. Separately, grade 4 adverse events were reported.", True),
    ],
)
def test_safety_signal_ignores_negated_wording(why_stopped: str, expected: bool) -> None:
    assert reports_safety_signal(why_stopped) is expected
