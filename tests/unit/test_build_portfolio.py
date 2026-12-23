"""The portfolio explorer must report only what the saved dossiers record, and ship no active content."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts" / "batch_25"
sys.path.insert(0, str(SCRIPTS))

import build_portfolio  # noqa: E402

PORTFOLIO = Path(__file__).resolve().parents[2] / "output" / "batch_25" / "portfolio"


def test_challenge_categories_collapse_to_five_families() -> None:
    assert build_portfolio.normalise_category("clinical_failure_or_safety") == "clinical"
    assert build_portfolio.normalise_category("competing_ligands") == "ligand"
    assert build_portfolio.normalise_category("competing_ligand_or_signal") == "ligand"
    assert build_portfolio.normalise_category("cellular_attribution") == "attribution"
    assert build_portfolio.normalise_category("spatial_contradiction") == "spatial"
    assert build_portfolio.normalise_category("functional_direction_contradiction") == "spatial"
    assert build_portfolio.normalise_category("circularity_or_inference") == "other"


def test_reason_class_follows_the_adjudicator_wording() -> None:
    assert build_portfolio.reason_class("Rejected: verified CRITICAL challenge") == "critical"
    assert build_portfolio.reason_class("Blocked owing to insufficient Tier 2 research depth (3 < 6)") == "depth"
    assert build_portfolio.reason_class("Deferred to revision cycle 1 in light of 12 MAJOR adversarial findings") == "major"


def test_source_links_point_at_the_record_not_at_a_search() -> None:
    assert build_portfolio.source_url("PMID:15079087") == "https://pubmed.ncbi.nlm.nih.gov/15079087/"
    assert build_portfolio.source_url("NCT02387216") == "https://clinicaltrials.gov/study/NCT02387216"
    assert build_portfolio.source_url("omnipath:ligrecextra") is None


def test_passage_trim_keeps_the_quotation_inside_the_window() -> None:
    quote = "the quotation that must stay visible"
    passage = "x" * 2000 + quote + "y" * 2000
    trimmed = build_portfolio.trim_passage(passage, quote, width=700)
    assert quote in trimmed
    assert len(trimmed) <= 702


def test_figures_are_made_responsive_and_stripped_of_active_content() -> None:
    raw = (
        '<?xml version="1.0"?><svg viewBox="0 0 10 10" width="10px" height="10px" onload="x()">'
        '<defs><marker id="arrow"/></defs><script>alert(1)</script>'
        '<path marker-end="url(#arrow)" onclick="y()"/></svg>'
    )
    svg = build_portfolio.prepare_svg(raw, "07")
    assert "<script" not in svg and "onload" not in svg and "onclick" not in svg
    assert 'width="10px"' not in svg and 'height="10px"' not in svg
    assert 'id="p07_arrow"' in svg and "url(#p07_arrow)" in svg


def test_figures_with_foreign_content_are_refused() -> None:
    with pytest.raises(ValueError):
        build_portfolio.prepare_svg('<svg viewBox="0 0 1 1"><foreignObject/></svg>', "01")


@pytest.mark.skipif(not (PORTFOLIO / "portfolio_summary.json").exists(), reason="portfolio not built")
def test_built_portfolio_is_internally_consistent() -> None:
    summary = json.loads((PORTFOLIO / "portfolio_summary.json").read_text(encoding="utf-8"))
    counts = summary["meta"]["counts"]
    programmes = summary["programmes"]
    assert counts["programmes"] == len(programmes) == 25
    assert counts["promote"] + counts["revise"] + counts["reject"] == counts["programmes"]
    assert counts["reviseDepth"] + counts["reviseMajor"] + counts["rejectCritical"] + counts["promote"] == counts["programmes"]
    assert summary["meta"]["totals"]["challenges"] == sum(p["ch"]["total"] for p in programmes)
    assert {row["num"] for row in summary["ledger"]} == {p["num"] for p in programmes}
    assert all(p["crate"]["ok"] and p["crate"]["filesOk"] == p["crate"]["files"] for p in programmes)


@pytest.mark.skipif(not (PORTFOLIO / "detail" / "01.json").exists(), reason="portfolio not built")
def test_every_displayed_quotation_is_an_exact_substring_of_its_passage() -> None:
    for path in sorted((PORTFOLIO / "detail").glob("*.json")):
        detail = json.loads(path.read_text(encoding="utf-8"))
        for item in [*detail["claims"], *detail["challenges"]]:
            assert item["exact"], f"{path.name}: {item.get('id')}"
            if item["quote"]:
                assert item["quote"] in item["passage"], f"{path.name}: {item.get('id')}"
        assert set(detail["corrections"]) <= {c["id"] for c in detail["claims"]}, path.name
    for path in sorted((PORTFOLIO / "svg").glob("*.svg")):
        text = path.read_text(encoding="utf-8").lower()
        assert "<script" not in text and "javascript:" not in text, path.name
