"""Unit tests for the sealed spatial test specification and its compiler."""

from __future__ import annotations

from pathlib import Path

import pytest

from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.spatial import SpecDriftError, assert_sealed, compile_spatial_spec
from nichecompass_agent.spatial.compiler import choose_reference_cell_type

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def _spec():
    nc_input = load_fixture(FIXTURE_PATH)
    return compile_spatial_spec(nc_input, nc_input.gene_programmes[0])


def test_compiled_spec_is_sealed_and_deterministic() -> None:
    first = _spec()
    second = _spec()

    assert len(first.canonical_sha256) == 64
    assert first.canonical_sha256 == second.canonical_sha256
    assert first.verify_hash() is True
    assert_sealed(first)


def test_editing_a_threshold_after_sealing_is_detected() -> None:
    spec = _spec()
    spec.threshold.effect_min = 0.01

    assert spec.verify_hash() is False
    with pytest.raises(SpecDriftError):
        assert_sealed(spec)


def test_unsealed_spec_is_refused() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    spec = compile_spatial_spec(nc_input, nc_input.gene_programmes[0])
    spec.canonical_sha256 = ""

    with pytest.raises(SpecDriftError):
        assert_sealed(spec)


def test_outcome_signature_excludes_the_ligand_and_its_receptors() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    programme = nc_input.gene_programmes[0]
    spec = compile_spatial_spec(nc_input, programme)

    signature = set(spec.outcome.signature)
    receptors = {
        g.symbol
        for g in list(programme.prior_masked_genes) + list(programme.de_novo_addon_genes)
        if "receptor" in g.nichecompass_role
    }
    assert spec.sender.ligand not in signature
    assert receptors
    assert signature.isdisjoint(receptors)
    assert signature, "the outcome signature must not be empty"


def test_reference_cell_type_is_neither_sender_nor_receiver() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    programme = nc_input.gene_programmes[0]
    spec = compile_spatial_spec(nc_input, programme)
    reference = choose_reference_cell_type(
        nc_input,
        sender=spec.sender.cell_type,
        receiver=spec.receiver.cell_type,
    )

    assert reference == spec.composition.reference_cell_type
    assert reference not in {spec.sender.cell_type, spec.receiver.cell_type}


def test_contact_radius_stays_inside_the_ncem_interaction_length() -> None:
    from nichecompass_agent.spatial.compiler import (
        DEFAULT_CONTACT_RADIUS_UM,
        NCEM_INTERACTION_LENGTH_UM,
    )

    spec = _spec()
    assert spec.k_microns == DEFAULT_CONTACT_RADIUS_UM
    assert spec.k_microns < NCEM_INTERACTION_LENGTH_UM
