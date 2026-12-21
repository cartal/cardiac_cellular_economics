"""Native ClinicalTrials.gov API v2 client for unpublished and terminated trial screening.

Queries https://clinicaltrials.gov/api/v2/studies (public domain US NLM API)
to surface terminated, withdrawn, suspended, or completed clinical trials for
candidate targets in the target disease indication, countering the 20% to 50%
clinical trial publication bias documented in biomedical literature.
"""

from __future__ import annotations

from typing import Any

from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.research_swarm.verifier import verify_challenge
from nichecompass_agent.schemas import AdversarialChallenge, Severity

CT_GOV_V2_STUDIES = "https://clinicaltrials.gov/api/v2/studies"


async def search_terminated_trials_v2(
    target_terms: list[str],
    condition: str,
    http_client: CachedAsyncHTTPClient,
    page_size: int = 5,
) -> list[AdversarialChallenge]:
    """Query ClinicalTrials.gov API v2 for terminated/withdrawn/suspended trials."""
    if http_client.offline_mode or not target_terms:
        return []

    term_query = " OR ".join(target_terms[:4])
    params: dict[str, Any] = {
        "query.cond": condition,
        "query.intr": term_query,
        "filter.overallStatus": "TERMINATED,WITHDRAWN,SUSPENDED",
        "pageSize": page_size,
        "format": "json",
    }

    try:
        payload = await http_client.get_json(CT_GOV_V2_STUDIES, params=params)
        studies = payload.get("studies", []) if isinstance(payload, dict) else []
    except Exception:
        return []

    challenges: list[AdversarialChallenge] = []
    for idx, study in enumerate(studies[:page_size], start=1):
        proto = study.get("protocolSection", {})
        ident = proto.get("identificationModule", {})
        status_mod = proto.get("statusModule", {})
        nct_id = str(ident.get("nctId", "NCT_UNKNOWN"))
        title = str(ident.get("briefTitle", "Untitled trial"))
        overall_status = str(status_mod.get("overallStatus", "TERMINATED"))
        why_stopped = str(status_mod.get("whyStopped", "Reason not specified in registry."))

        passage = (
            f"ClinicalTrials.gov registry record {nct_id} ({title}): "
            f"overallStatus={overall_status}. whyStopped: {why_stopped}"
        )
        quote = f"overallStatus={overall_status}. whyStopped: {why_stopped}"
        severity = (
            Severity.CRITICAL
            if any(k in why_stopped.lower() for k in ("toxic", "safety", "death", "adverse", "fatal"))
            else Severity.MAJOR
        )
        challenges.append(
            verify_challenge(
                AdversarialChallenge(
                    challenge_id=f"ctgov_v2_{idx:03d}",
                    category="clinical_failure_or_safety",
                    description=f"ClinicalTrials.gov API v2 {overall_status} trial {nct_id}: {title}",
                    severity=severity,
                    source_id=f"ClinicalTrials:{nct_id}",
                    verbatim_quote=quote,
                    source_passage=passage,
                    suggested_revision=(
                        f"Inspect ClinicalTrials.gov {nct_id} termination rationale prior to "
                        f"advancing this target modality."
                    ),
                )
            )
        )
    return challenges
