"""Unit tests for commercial licence guardrails and OmniPath enforcement."""

from __future__ import annotations

import pytest

from nichecompass_agent.compliance.guardrails import (
    CommercialLicenceViolationError,
    assert_source_permitted,
    enforce_omnipath_commercial_params,
    filter_hpa_commercial_fields,
)


def test_omnipath_hardcodes_commercial_licence() -> None:
    params = enforce_omnipath_commercial_params({"partners": "SPP1,CD44"})
    assert params["license"] == "commercial"
    assert params["partners"] == "SPP1,CD44"


def test_omnipath_rejects_academic_licence_override() -> None:
    with pytest.raises(CommercialLicenceViolationError):
        enforce_omnipath_commercial_params({"license": "academic"})


@pytest.mark.parametrize(
    "blocked",
    [
        "SemMedDB",
        "Enrichr",
        "ARCHS4",
        "KEGG",
        "COSMIC",
        "OncoKB",
        "Human Cytokine Dictionary",
        "decoupler.viper",
    ],
)
def test_blocked_non_commercial_sources_raise(blocked: str) -> None:
    with pytest.raises(CommercialLicenceViolationError):
        assert_source_permitted(blocked)


def test_hpa_commercial_filter_strips_non_commercial_subsets() -> None:
    raw = {
        "Gene": "POSTN",
        "t_RNA_breast": 124.5,
        "AlphaFold3_structure": "NC_SUBSET",
        "ProteinTalks-DB_score": 0.9,
        "GTEx_tpm": 45.2,
    }
    cleaned = filter_hpa_commercial_fields(raw)
    assert "Gene" in cleaned
    assert "t_RNA_breast" in cleaned
    assert "AlphaFold3_structure" not in cleaned
    assert "ProteinTalks-DB_score" not in cleaned
    assert "GTEx_tpm" not in cleaned
