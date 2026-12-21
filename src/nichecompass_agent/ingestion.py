"""NicheCompass fixture ingestion, OLS4 ontology normalisation, and prior tagging.

Loads the NicheCompass aggregate fixture, verifies the SDC airlock status,
normalises EFO and MONDO disease identifiers via the EMBL-EBI OLS4 REST API,
and ensures every programme gene carries an explicit prior-masked or de novo
provenance tag to prevent circular validation.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.compliance.guardrails import assert_sdc_airlock_aggregate_only
from nichecompass_agent.schemas import (
    CircularityFlag,
    NicheCompassInput,
    NormalisedOntologyTerm,
)

DEFAULT_OLS4_BASE_URL = "https://www.ebi.ac.uk/ols4/api"


def load_fixture(fixture_path: str | Path) -> NicheCompassInput:
    """Load and validate a NicheCompass aggregate JSON fixture."""
    path = Path(fixture_path)
    with path.open("r", encoding="utf-8") as handle:
        raw: dict[str, Any] = json.load(handle)

    parsed = NicheCompassInput.model_validate(raw)
    assert_sdc_airlock_aggregate_only(parsed.fixture_metadata.sdc_airlock_status)

    # Enforce deterministic provenance tagging on every programme gene
    for programme in parsed.gene_programmes:
        for gene in programme.prior_masked_genes:
            gene.circularity_flag = CircularityFlag.PRIOR_MASKED
        for gene in programme.de_novo_addon_genes:
            gene.circularity_flag = CircularityFlag.DE_NOVO_UNMASKED

    return parsed


async def normalise_ontology_term_ols4(
    term_id: str,
    fallback_label: str,
    http_client: CachedAsyncHTTPClient,
    ols4_base_url: str | None = None,
) -> NormalisedOntologyTerm:
    """Normalise an EFO or MONDO identifier via the EMBL-EBI OLS4 REST API.

    Falls back cleanly to a deterministic local record when offline or if the
    upstream OLS4 service is unreachable.
    """
    base_url = (ols4_base_url or os.getenv("OLS4_BASE_URL") or DEFAULT_OLS4_BASE_URL).rstrip("/")
    prefix = term_id.split(":", maxsplit=1)[0].lower()
    obo_id = term_id.replace(":", "_")

    try:
        payload = await http_client.get_json(
            f"{base_url}/ontologies/{prefix}/terms",
            params={"short_form": obo_id},
        )
        terms = payload.get("_embedded", {}).get("terms", [])
        if terms:
            top = terms[0]
            raw_label = str(top.get("label", fallback_label))
            is_obsolete = bool(top.get("is_obsolete")) or raw_label.lower().startswith("obsolete_")
            clean_label = fallback_label if is_obsolete else raw_label
            source_note = (
                f"EMBL-EBI OLS4 REST API (deprecated term '{raw_label}'; retained active label)"
                if is_obsolete
                else "EMBL-EBI OLS4 REST API"
            )
            return NormalisedOntologyTerm(
                input_id=term_id,
                ontology=prefix.upper(),
                iri=top.get("iri", f"http://purl.obolibrary.org/obo/{obo_id}"),
                label=clean_label,
                synonyms=list(top.get("synonyms") or [])[:10],
                normalisation_source=source_note,
            )
    except Exception:
        pass

    return NormalisedOntologyTerm(
        input_id=term_id,
        ontology=prefix.upper(),
        iri=f"http://purl.obolibrary.org/obo/{obo_id}",
        label=fallback_label,
        synonyms=[],
        normalisation_source="Local OLS4 Fallback (offline or unreachable)",
    )


async def ingest_nichecompass_input(
    fixture_path: str | Path,
    http_client: CachedAsyncHTTPClient,
) -> NicheCompassInput:
    """Load the fixture and normalise both EFO and MONDO identifiers via OLS4."""
    nc_input = load_fixture(fixture_path)
    indication = nc_input.niche_metadata.disease_indication

    nc_input.normalised_efo = await normalise_ontology_term_ols4(
        term_id=indication.efo_id,
        fallback_label=indication.label,
        http_client=http_client,
    )
    nc_input.normalised_mondo = await normalise_ontology_term_ols4(
        term_id=indication.mondo_id,
        fallback_label=indication.label,
        http_client=http_client,
    )
    return nc_input
