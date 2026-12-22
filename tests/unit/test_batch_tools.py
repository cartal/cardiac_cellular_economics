"""Offline tests for the batch tooling: quote checker, passage index, heartbeats, dashboard chips."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts" / "batch_25"
sys.path.insert(0, str(SCRIPTS))

import fulltext  # noqa: E402
import passages  # noqa: E402

JATS = """<article><front><article-meta>
<article-id pub-id-type="pmcid">PMC123</article-id>
<abstract><p>Fibroblast NRG1 activates HER3 in luminal tumour cells.</p></abstract></article-meta></front>
<body><sec><p>In all datasets, expression of <italic>NRG1</italic> was higher in the stromal compartment
(Fig. 1B). This indicates a paracrine \u201cstromal\u201d source of the ligand in tumour tissue.</p>
<p>A second paragraph about an unrelated kinase assay that mentions nothing of interest at all.</p></sec></body></article>"""


def test_parse_jats_joins_inline_tags_without_stray_spaces() -> None:
    paragraph_list = fulltext.parse_jats(JATS)
    assert paragraph_list[0].startswith("Fibroblast NRG1 activates HER3")
    assert "expression of NRG1 was higher" in paragraph_list[1]


def test_find_quote_forgives_typography_but_returns_the_papers_own_characters() -> None:
    paragraph_list = fulltext.parse_jats(JATS)
    hit = fulltext.find_quote(paragraph_list, 'a paracrine "stromal" source of the ligand')
    assert hit is not None
    assert hit["verbatim_quote"] == "a paracrine \u201cstromal\u201d source of the ligand"
    assert hit["exact_as_given"] is False
    assert hit["verbatim_quote"] in hit["source_passage"]
    assert fulltext.find_quote(paragraph_list, "this sentence was invented") is None


def test_passage_index_returns_exact_quotes_ranked_and_filtered_by_year(tmp_path: Path) -> None:
    db = passages.connect(tmp_path)
    full = fulltext.parse_jats(JATS)
    meta = {"pmid": "1", "pmcid": "PMC123", "doi": None, "year": "2021", "title": "Stromal NRG1"}
    assert passages.store(db, meta, full, "full_text_xml") > 0
    old = {"pmid": "2", "pmcid": None, "doi": None, "year": "2009", "title": "Old abstract"}
    passages.store(db, old, ["Heregulin signalling in breast cancer cells was studied in vitro here."], "abstract")
    db.commit()
    db.close()

    hits = passages.search(tmp_path, "NRG1 stromal paracrine", k=5, since=None, depth=None, require_all=False)
    assert hits and hits[0]["source_id"] == "PMID:1"
    assert all(h["verbatim_quote"] in h["source_passage"] for h in hits)
    assert hits[0]["retrieval_depth"] == "full_text_xml"
    recent = passages.search(tmp_path, "heregulin breast", k=5, since=2019, depth=None, require_all=False)
    assert all(h["year"] >= 2019 for h in recent)
    abstracts = passages.search(tmp_path, "heregulin breast", k=5, since=None, depth="abstract", require_all=True)
    assert abstracts and abstracts[0]["retrieval_depth"] == "abstract"


def test_full_text_replaces_an_abstract_but_never_the_other_way(tmp_path: Path) -> None:
    db = passages.connect(tmp_path)
    meta = {"pmid": "7", "pmcid": "PMC7", "doi": None, "year": "2022", "title": "Paper"}
    passages.store(db, meta, ["Short abstract sentence about NRG1 signalling in tumours."], "abstract")
    passages.store(db, meta, ["A full text paragraph that discusses NRG1 signalling in tumours in depth."], "full_text_xml")
    assert db.execute("SELECT depth FROM papers WHERE key='7'").fetchone()[0] == "full_text_xml"
    assert passages.store(db, meta, ["Another abstract."], "abstract") == 0
    assert db.execute("SELECT depth FROM papers WHERE key='7'").fetchone()[0] == "full_text_xml"


def test_search_survives_punctuation_in_the_query(tmp_path: Path) -> None:
    db = passages.connect(tmp_path)
    passages.store(db, {"pmid": "3", "pmcid": None, "doi": None, "year": "2020", "title": "T"},
                   ["ERBB2-ERBB3 heterodimers respond to neuregulin in luminal tumour cells."], "abstract")
    db.commit()
    db.close()
    hits = passages.search(tmp_path, 'ERBB2-ERBB3 "neuregulin" (AND OR) *', 5, None, None, False)
    assert hits


def test_heartbeat_script_appends_one_json_line(tmp_path: Path) -> None:
    subprocess.run([sys.executable, "-I", str(SCRIPTS / "heartbeat.py"), str(tmp_path), "A1", "reading", "7", "note"],
                   check=True)
    line = json.loads((tmp_path / "progress.jsonl").read_text().splitlines()[0])
    assert line["role"] == "A1" and line["state"] == "reading" and line["claims"] == 7


def test_dashboard_shows_local_stage_chips_with_totals() -> None:
    from nichecompass_agent.ui_templates import BatchLiveStatus, SubagentRow, render_batch_portfolio_status_html

    html = render_batch_portfolio_status_html(BatchLiveStatus(
        run_label="test", total_programmes=25,
        subagents=[SubagentRow(programme_id="local", role="prefetch", state="running", claims=7, total=25),
                   SubagentRow(programme_id="06", role="A1", state="reading", claims=4)]))
    assert "local prefetch running 7/25" in html
    assert "06 A1 reading 4" in html


def test_programme_filter_and_status_record(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import local_pipeline

    assert all(i.split("_")[0] in {"06", "07"} for i in local_pipeline.programme_ids("6,07"))
    monkeypatch.setattr(local_pipeline, "STATUS", tmp_path / "local_status.json")
    local_pipeline.record("prefetch", 3, 25, "4 processes")
    payload = json.loads((tmp_path / "local_status.json").read_text())
    assert payload["stages"]["prefetch"]["done"] == 3 and payload["stages"]["prefetch"]["total"] == 25


def test_spelling_variants_and_gene_aliases_widen_the_query_without_widening_the_quote() -> None:
    assert passages.spelling_variants("tumour") == {"tumour", "tumor"}
    assert "signalling" in passages.spelling_variants("signaling")
    expression = passages.match_expression("PD-L1 tumour AND CD274", True, {"CD274": ["PD-L1", "B7-H1"]})
    assert '"tumor"' in expression and '"B7-H1"' in expression and "AND AND" not in expression


def test_british_query_finds_american_text_and_read_returns_the_paper_in_order(tmp_path: Path) -> None:
    db = passages.connect(tmp_path)
    meta = {"pmid": "9", "pmcid": "PMC9", "doi": None, "year": "2024", "title": "Signaling in tumors"}
    passages.store(db, meta, ["Tumor cells use autocrine signaling to sustain NRG1 dependent growth in vitro.",
                              "A second paragraph describes the sample size of twelve patients in the cohort."],
                   "full_text_xml")
    db.commit()
    db.close()
    hits = passages.search(tmp_path, "tumour signalling autocrine", 3, None, None, False)
    assert hits and hits[0]["source_id"] == "PMID:9"
    paper = passages.read(tmp_path, "PMID:9", 10000)
    assert paper["found"] and paper["paragraphs_total"] == 2 and paper["text"][0].startswith("Tumor cells")
    assert passages.read(tmp_path, "PMID:404", 100)["found"] is False
