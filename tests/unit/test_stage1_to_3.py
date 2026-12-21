"""Unit tests for Stage 1 relevance scoring, Stage 3 online-FDR, RO-Crate, and Census guardrails."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from nichecompass_agent.clients.llm_adapter import score_passage_relevance
from nichecompass_agent.compliance.guardrails import CommercialLicenceViolationError
from nichecompass_agent.compliance.online_fdr import OnlineFDRLedger
from nichecompass_agent.compliance.provenance import write_ro_crate_metadata
from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_quadruple
from nichecompass_agent.spatial_atlas_scorer import (
    score_programme_in_census,
    validate_scoring_method,
)

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def test_relevance_scorer_prefers_indication_matched_de_novo_passages() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    quadruple = compile_quadruple(nc_input)

    breast_rel = score_passage_relevance(
        title="SPP1 macrophages drive POSTN and CTHRC1 myofibroblasts in invasive breast carcinoma",
        passage="In human breast cancer stroma, SPP1+ macrophages activate CD44+ myofibroblasts expressing POSTN and CTHRC1.",
        quadruple=quadruple,
    )
    off_target_rel = score_passage_relevance(
        title="Renal cell carcinoma tyrosine kinase inhibitor trial",
        passage="Patients with renal cell carcinoma received sunitinib therapy.",
        quadruple=quadruple,
    )
    assert breast_rel.indication_matched is True
    assert off_target_rel.indication_matched is False
    assert breast_rel.score > off_target_rel.score + 0.5


def test_online_fdr_ledger_tracks_wealth_and_discoveries(tmp_path: Path) -> None:
    ledger = OnlineFDRLedger(tmp_path / "fdr.json", initial_alpha=0.05)
    entry1 = ledger.record_test("abc123", "SPP1_combined_GP", empirical_p_value=0.0004, revision_number=0)
    assert entry1["rejected_null"] is True
    assert entry1["test_index"] == 1

    entry2 = ledger.record_test("def456", "Null_GP", empirical_p_value=0.45, revision_number=0)
    assert entry2["rejected_null"] is False
    assert ledger.data["total_tests"] == 2
    assert ledger.data["total_discoveries"] == 1


def test_ro_crate_metadata_records_sha256_digests(tmp_path: Path) -> None:
    sample_file = tmp_path / "dossier.json"
    sample_file.write_text('{"ok": true}', encoding="utf-8")
    crate_path = write_ro_crate_metadata(
        output_dir=tmp_path,
        fixture_path=FIXTURE_PATH,
        pre_registration_sha256="a" * 64,
        artefact_paths={"dossier_json": str(sample_file)},
        verdict="PROMOTE",
        revision_count=0,
    )
    payload = json.loads(crate_path.read_text(encoding="utf-8"))
    graph = payload["@graph"]
    file_nodes = [n for n in graph if n.get("@type") == "File"]
    assert len(file_nodes) == 2
    assert all(len(n["sha256"]) == 64 for n in file_nodes)


def test_spatial_atlas_scorer_blocks_viper_and_reports_unprovisioned_env() -> None:
    with pytest.raises(CommercialLicenceViolationError):
        validate_scoring_method("viper")

    assert validate_scoring_method("aucell") == "aucell"
    res = score_programme_in_census(["SPP1", "POSTN", "CTHRC1"])
    assert res["status"] in {"SPATIAL_ENV_NOT_PROVISIONED", "SCORED"}
