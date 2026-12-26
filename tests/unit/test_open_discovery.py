"""Unit tests for the standardised Open Citation-Graph Discovery provider and batch uniformity guard."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2] / "scripts" / "batch_25"
sys.path.insert(0, str(SCRIPTS_DIR))

import local_pipeline  # noqa: E402
import open_discovery  # noqa: E402


def test_clean_doi_normalises_variants() -> None:
    assert open_discovery.clean_doi("https://doi.org/10.1038/s41591-024-03215-z.") == "10.1038/s41591-024-03215-z"
    assert open_discovery.clean_doi("doi: 10.1172/JCI174092") == "10.1172/JCI174092"
    assert open_discovery.clean_doi("not-a-doi") is None
    assert open_discovery.clean_doi(None) is None


def test_query_plan_covers_all_four_axes_and_de_novo_genes() -> None:
    brief = {
        "programme_name": "CXCL13_CXCR5_combined_GP",
        "disease_label": "invasive breast carcinoma",
        "mediating_ligands": ["CXCL13", "LTB"],
        "mediating_receptors": ["CXCR5", "LTBR"],
        "downstream_de_novo_targets": ["MZB1", "JCHAIN", "FDCSP", "CR2"],
    }
    plan = open_discovery.build_query_plan(brief)
    axes = {p["axis"] for p in plan}
    assert axes == {"mechanism", "de_novo_gene", "spatial_atlas", "adversarial"}
    dn_genes = {p["gene"] for p in plan if p["axis"] == "de_novo_gene"}
    assert dn_genes == {"MZB1", "JCHAIN", "FDCSP", "CR2"}


def test_select_balanced_dois_is_deterministic_and_balanced() -> None:
    cands = [
        {"doi": f"10.1000/adv-{i}", "score": 6.0, "year": 2024, "era": "2024_2026", "axis": "adversarial"}
        for i in range(5)
    ] + [
        {"doi": f"10.1000/dn-{i}", "score": 7.0, "year": 2021, "era": "2019_2023", "axis": "de_novo_gene"}
        for i in range(5)
    ] + [
        {"doi": f"10.1000/sp-{i}", "score": 8.0, "year": 2025, "era": "2024_2026", "axis": "spatial_atlas"}
        for i in range(5)
    ]
    sel1 = open_discovery.select_balanced_dois(cands, max_dois=10)
    sel2 = open_discovery.select_balanced_dois(list(reversed(cands)), max_dois=10)
    assert [c["doi"] for c in sel1] == [c["doi"] for c in sel2]
    assert len(sel1) == 10
    assert {c["axis"] for c in sel1} == {"adversarial", "de_novo_gene", "spatial_atlas"}


def test_uniformity_guard_blocks_mixed_undermind_batch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(local_pipeline, "BATCH", tmp_path)
    (tmp_path / "01_prog").mkdir()
    (tmp_path / "02_prog").mkdir()
    (tmp_path / "01_prog" / "undermind_dois.txt").write_text("10.1000/a\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="Uniformity guard blocked mixed-provider batch"):
        local_pipeline.assert_uniform_discovery_provider(["01_prog", "02_prog"], "undermind")
    # Uniform open_citation_graph passes when both carry discovery_dois.txt
    (tmp_path / "01_prog" / "discovery_dois.txt").write_text("10.1000/a\n", encoding="utf-8")
    (tmp_path / "02_prog" / "discovery_dois.txt").write_text("10.1000/b\n", encoding="utf-8")
    local_pipeline.assert_uniform_discovery_provider(["01_prog", "02_prog"], "open_citation_graph")
