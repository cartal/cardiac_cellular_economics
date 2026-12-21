"""Unit tests for Pydantic v2 schemas and SHA-256 pre-registration hashing."""

from __future__ import annotations

from pathlib import Path

from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.schemas import CircularityFlag

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def test_fixture_loads_and_tags_provenance() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    assert nc_input.niche_metadata.niche_id == "niche_04"
    programme = nc_input.gene_programmes[0]
    assert programme.programme_name == "SPP1_combined_GP"
    assert all(g.circularity_flag == CircularityFlag.PRIOR_MASKED for g in programme.prior_masked_genes)
    assert all(g.circularity_flag == CircularityFlag.DE_NOVO_UNMASKED for g in programme.de_novo_addon_genes)


def test_preregistration_sha256_is_deterministic_and_tamper_evident() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    spec = compile_and_seal_spec(nc_input)

    assert len(spec.canonical_sha256) == 64
    assert spec.verify_hash() is True

    # Mutating a pre-registered threshold after sealing must invalidate the hash
    spec.online_fdr_alpha = 0.25
    assert spec.verify_hash() is False
