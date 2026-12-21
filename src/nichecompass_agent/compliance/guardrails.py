"""Commercial licence guardrails, SDC airlock checks, and OmniPath enforcement.

Ensures that blocked non-commercial databases (SemMedDB, Enrichr, ARCHS4, KEGG,
COSMIC, OncoKB, Human Cytokine Dictionary, decoupler viper) are rejected at
runtime and that OmniPath queries always hardcode license=commercial.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

DEFAULT_POLICY_PATH = Path(__file__).resolve().parents[3] / "configs" / "licence_policy.yaml"

BLOCKED_SOURCES: frozenset[str] = frozenset(
    {
        "semmeddb",
        "enrichr",
        "archs4",
        "human_cytokine_dictionary",
        "disgenet",
        "kegg",
        "cosmic",
        "oncokb",
        "decoupler.viper",
        "viper",
    }
)

HPA_EXCLUDED_SUBSETS: frozenset[str] = frozenset(
    {
        "AlphaFold3",
        "ProteinTalks-DB",
        "GTEx",
        "TCGA",
        "DepMap",
        "OpenCell",
        "BioPlex",
    }
)


class CommercialLicenceViolationError(RuntimeError):
    """Raised when a blocked or non-commercial resource or parameter is requested."""


def load_licence_policy(policy_path: Path | None = None) -> dict[str, Any]:
    """Load the YAML commercial licence policy."""
    path = policy_path or DEFAULT_POLICY_PATH
    if not path.exists():
        return {"blocked_sources": [{"name": name} for name in sorted(BLOCKED_SOURCES)]}
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def assert_source_permitted(source_name: str) -> None:
    """Raise CommercialLicenceViolationError if source_name is commercially blocked."""
    normalised = source_name.strip().lower().replace(" ", "_").replace("-", "_")
    if normalised in BLOCKED_SOURCES:
        raise CommercialLicenceViolationError(
            f"Source '{source_name}' is blocked by the commercial licence policy."
        )


def enforce_omnipath_commercial_params(params: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return a copy of OmniPath query parameters with license='commercial' hardcoded.

    Raises CommercialLicenceViolationError if a caller explicitly attempts to
    override license with a non-commercial value.
    """
    cleaned = dict(params or {})
    requested = cleaned.get("license")
    if requested is not None and str(requested).strip().lower() != "commercial":
        raise CommercialLicenceViolationError(
            f"OmniPath license parameter must be 'commercial', got '{requested}'."
        )
    cleaned["license"] = "commercial"
    return cleaned


def filter_hpa_commercial_fields(record: dict[str, Any]) -> dict[str, Any]:
    """Remove HPA fields originating from third-party non-commercial subsets."""
    filtered: dict[str, Any] = {}
    for key, value in record.items():
        lower_key = key.lower()
        if any(excluded.lower() in lower_key for excluded in HPA_EXCLUDED_SUBSETS):
            continue
        filtered[key] = value
    return filtered


def assert_sdc_airlock_aggregate_only(sdc_status: str) -> None:
    """Verify that input statistics passed the non-reconstructable aggregate airlock."""
    if sdc_status != "NON_RECONSTRUCTABLE_AGGREGATES_ONLY":
        raise ValueError(
            f"SDC airlock violation: expected NON_RECONSTRUCTABLE_AGGREGATES_ONLY, got '{sdc_status}'."
        )
