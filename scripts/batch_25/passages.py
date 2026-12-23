"""A local full-text passage index for one programme: exact sentences, no model tokens.

Reading papers is the most expensive thing a research worker does. This tool
moves that work onto the CPU. It downloads the open-access full text of every
candidate paper in parallel, splits it into sentences, and indexes them in
SQLite FTS5 with BM25 ranking. A worker then asks a question in a few words and
gets back the best matching sentences, each with the paragraph around it, the
paper's identifiers and an honest retrieval depth. Every sentence is a true
substring of the paper text, so a quote taken from it passes the verbatim
verifier for the right reason.

Commands (all take the programme directory first):

  build   index every candidate in prefetch.json (open-access full text where
          it exists, the abstract otherwise)
  add     add papers by PMID, PMCID or DOI, for example those that Undermind
          found but the prefetch did not
  search  rank sentences for a query, as JSON
  read    one paper's paragraphs in order, for the few papers a worker judges in full
  stats   what the index holds

Examples:
  python3 -I scripts/batch_25/passages.py build output/batch_25/06_hbc_nrg1_erbb3_gp
  python3 -I scripts/batch_25/passages.py add output/batch_25/06_hbc_nrg1_erbb3_gp 33692466 10.1038/s44320-025-00104-6
  python3 -I scripts/batch_25/passages.py search output/batch_25/06_hbc_nrg1_erbb3_gp "NRG1 fibroblast ERBB3 paracrine" --k 6 --since 2019
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fulltext import EPMC, _get, paragraphs, paragraphs_many  # noqa: E402

DB_NAME = "fulltext.sqlite"
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\[])")
MIN_SENTENCE, MAX_SENTENCE = 40, 700
WINDOW = 350


def era_of(year: int | None) -> str:
    if year is None:
        return "unknown"
    return "2024_2026" if year >= 2024 else "2019_2023" if year >= 2019 else "pre_2019"


def connect(programme_dir: Path) -> sqlite3.Connection:
    db = sqlite3.connect(programme_dir / DB_NAME)
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS papers(
            key TEXT PRIMARY KEY, pmid TEXT, pmcid TEXT, doi TEXT, year INTEGER,
            era TEXT, title TEXT, depth TEXT);
        CREATE TABLE IF NOT EXISTS paragraphs(
            id INTEGER PRIMARY KEY, key TEXT, text TEXT);
        CREATE VIRTUAL TABLE IF NOT EXISTS sentences USING fts5(
            text, key UNINDEXED, para_id UNINDEXED, tokenize='porter unicode61');
        """
    )
    return db


# "AREG amphiregulin, FGF basic fibroblast growth factor, ..." is an abbreviation list, not a finding.
ABBREVIATION_ITEM = re.compile(r"\b[A-Z][A-Za-z0-9]{1,8}\s+[a-z][a-z\- ]{3,40}(?:,|;|\.|$)")


FINITE_VERB = re.compile(r"\b(is|are|was|were|has|have|had|can|may|did|does|do|show\w*|increas\w*|decreas\w*|"
                         r"promot\w*|induc\w*|inhibit\w*|activat\w*|suppress\w*|express\w*|require\w*|"
                         r"mediat\w*|bind\w*|bound|led|lead\w*)\b")


def usable(sentence: str) -> bool:
    if not MIN_SENTENCE <= len(sentence) <= MAX_SENTENCE:
        return False
    items = len(ABBREVIATION_ITEM.findall(sentence))
    return items < 3 and not (items >= 2 and not FINITE_VERB.search(sentence))


def sentences_of(paragraph: str) -> list[str]:
    return [s.strip() for s in SENTENCE_SPLIT.split(paragraph) if usable(s.strip())]


def store(db: sqlite3.Connection, meta: dict[str, Any], paragraph_list: list[str], depth: str) -> int:
    """Insert or upgrade one paper. A full-text record replaces an abstract-only one."""
    key = meta["pmid"] or meta["pmcid"] or meta["doi"]
    row = db.execute("SELECT depth FROM papers WHERE key=?", (key,)).fetchone()
    if row and (row[0] == "full_text_xml" or depth == "abstract"):
        return 0
    if row:
        db.execute("DELETE FROM sentences WHERE key=?", (key,))
        db.execute("DELETE FROM paragraphs WHERE key=?", (key,))
    year = int(meta["year"]) if meta.get("year") else None
    db.execute("INSERT OR REPLACE INTO papers VALUES (?,?,?,?,?,?,?,?)",
               (key, meta["pmid"], meta["pmcid"], meta.get("doi"), year, era_of(year), meta["title"], depth))
    added = 0
    for text in paragraph_list:
        cursor = db.execute("INSERT INTO paragraphs(key, text) VALUES (?,?)", (key, text))
        for sentence in sentences_of(text):
            db.execute("INSERT INTO sentences(text, key, para_id) VALUES (?,?,?)",
                       (sentence, key, cursor.lastrowid))
            added += 1
    return added


# --------------------------------------------------------------------------- build and add
def index_many(db: sqlite3.Connection, metas: list[dict[str, Any]], threads: int = 8) -> dict[str, int]:
    """Fetch full text in NCBI batches, fall back per paper to Europe PMC, then index."""
    counts = {"full_text_xml": 0, "abstract": 0, "empty": 0, "sentences": 0}
    wanted = [m["pmcid"] for m in metas if m.get("pmcid") and m.get("open_access", True)]
    full = paragraphs_many(wanted)
    missing = [m for m in metas if m.get("pmcid") and m.get("open_access", True) and m["pmcid"] not in full]
    if missing:
        with ThreadPoolExecutor(min(threads, len(missing))) as pool:
            for meta, text in zip(missing, pool.map(lambda m: paragraphs(m["pmcid"]), missing), strict=True):
                if text:
                    full[meta["pmcid"]] = text
    for meta in metas:
        text = full.get(meta.get("pmcid") or "")
        depth = "full_text_xml"
        if not text:
            abstract = (meta.get("abstract") or "").strip()
            text, depth = ([abstract] if abstract else []), "abstract"
        if not text:
            counts["empty"] += 1
            continue
        counts["sentences"] += store(db, meta, text, depth)
        counts[depth] += 1
    db.commit()
    return counts


def build(programme_dir: Path, maximum: int, threads: int, rebuild: bool = False) -> dict[str, int]:
    if rebuild:
        (programme_dir / DB_NAME).unlink(missing_ok=True)
    prefetch = json.loads((programme_dir / "prefetch.json").read_text(encoding="utf-8"))
    candidates = sorted(prefetch["literature"],
                        key=lambda h: (h["era"] != "2024_2026", -len(h["genes"]), -int(h["year"] or 0)))
    open_access = [c for c in candidates if c["open_access"] and c["pmcid"]][:maximum]
    chosen = {id(c): c for c in open_access}
    metas = [{"pmid": c["pmid"], "pmcid": c["pmcid"], "doi": None, "year": c["year"],
              "title": c["title"], "abstract": c["abstract"], "open_access": True} for c in open_access]
    metas += [{"pmid": c["pmid"], "pmcid": c["pmcid"], "doi": None, "year": c["year"],
               "title": c["title"], "abstract": c["abstract"], "open_access": False}
              for c in candidates if id(c) not in chosen]
    db = connect(programme_dir)
    counts = index_many(db, metas, threads)
    db.close()
    return counts


def resolve(identifier: str) -> dict[str, Any] | None:
    identifier = identifier.strip().replace("PMID:", "").replace("PMCID:", "")
    if identifier.upper().startswith("PMC"):
        query = f"PMCID:{identifier.upper()}"
    elif identifier.startswith("10."):
        query = f'DOI:"{identifier}"'
    else:
        query = f"EXT_ID:{identifier} AND SRC:MED"
    response = _get(f"{EPMC}/search", {"query": query, "format": "json", "resultType": "core", "pageSize": 1})
    hits = response.json().get("resultList", {}).get("result", []) if response else []
    if not hits:
        return None
    hit = hits[0]
    return {"pmid": hit.get("pmid"), "pmcid": hit.get("pmcid"), "doi": hit.get("doi"),
            "year": hit.get("pubYear"), "title": re.sub(r"<[^>]+>", "", hit.get("title", "")).strip(),
            "abstract": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", hit.get("abstractText", ""))).strip(),
            "open_access": hit.get("isOpenAccess") == "Y"}


def add(programme_dir: Path, identifiers: list[str], threads: int) -> list[dict[str, Any]]:
    with ThreadPoolExecutor(threads) as pool:
        metas = list(pool.map(resolve, identifiers))
    report = [{"id": i, "resolved": m is not None} for i, m in zip(identifiers, metas, strict=True)]
    db = connect(programme_dir)
    index_many(db, [m for m in metas if m], threads)
    for entry, meta in zip(report, metas, strict=True):
        if meta:
            key = meta["pmid"] or meta["pmcid"] or meta["doi"]
            row = db.execute("SELECT depth FROM papers WHERE key=?", (key,)).fetchone()
            entry.update({"source_id": f"PMID:{meta['pmid']}" if meta["pmid"] else key,
                          "retrieval_depth": row[0] if row else None, "title": meta["title"][:90]})
    db.close()
    return report


# --------------------------------------------------------------------------- search
OPERATORS = {"AND", "OR", "NOT", "NEAR"}
UK_TO_US = [("our", "or"), ("lling", "ling"), ("lled", "led"), ("isation", "ization"), ("ised", "ized"),
            ("ising", "izing"), ("ise", "ize"), ("oe", "e"), ("aem", "em")]
US_TO_UK = [("tumor", "tumour"), ("signaling", "signalling"), ("estrogen", "oestrogen"), ("behavior", "behaviour"),
            ("anemia", "anaemia"), ("edema", "oedema"), ("color", "colour"), ("ization", "isation"),
            ("ized", "ised"), ("izing", "ising"), ("ize", "ise")]


def spelling_variants(token: str) -> set[str]:
    """British and American spellings, so 'tumour' finds 'tumor' and 'signalling' finds 'signaling'."""
    out = {token}
    lower = token.lower()
    for uk, us in UK_TO_US:
        if uk in lower:
            out.add(lower.replace(uk, us))
    for us, uk in US_TO_UK:
        if us in lower:
            out.add(lower.replace(us, uk))
    return out


def load_aliases(programme_dir: Path) -> dict[str, list[str]]:
    path = programme_dir / "prefetch.json"
    if not path.exists():
        return {}
    ot = json.loads(path.read_text(encoding="utf-8")).get("opentargets", {})
    return {symbol.upper(): info.get("aliases", []) for symbol, info in ot.items() if isinstance(info, dict)}


def match_expression(query: str, require_all: bool, aliases: dict[str, list[str]] | None = None) -> str:
    """FTS5 expression: spelling variants and known gene aliases are alternatives for each word."""
    aliases = aliases or {}
    parts = []
    for token in re.findall(r"[A-Za-z0-9][A-Za-z0-9_\-]*", query):
        if token in OPERATORS:
            continue
        variants = spelling_variants(token) | set(aliases.get(token.upper(), []))
        parts.append("(" + " OR ".join(f'"{v}"' for v in sorted(variants)) + ")" if len(variants) > 1
                     else f'"{token}"')
    return (" AND " if require_all else " OR ").join(parts)


def search(programme_dir: Path, query: str, k: int, since: int | None, depth: str | None,
           require_all: bool) -> list[dict[str, Any]]:
    """Sentences containing every query word first, then, unless --all, those containing any."""
    aliases = load_aliases(programme_dir)
    hits = ranked(programme_dir, match_expression(query, True, aliases), k, since, depth)
    if not require_all and len(hits) < k:
        seen = {h["verbatim_quote"] for h in hits}
        hits += [h for h in ranked(programme_dir, match_expression(query, False, aliases), k * 2, since, depth)
                 if h["verbatim_quote"] not in seen][: k - len(hits)]
    return hits


def ranked(programme_dir: Path, expression: str, k: int, since: int | None, depth: str | None) -> list[dict[str, Any]]:
    db = connect(programme_dir)
    if not expression:
        return []
    sql = """
        SELECT s.text, s.key, s.para_id, p.pmid, p.pmcid, p.year, p.title, p.depth, bm25(sentences)
        FROM sentences s JOIN papers p ON p.key = s.key
        WHERE sentences MATCH ?
    """
    args: list[Any] = [expression]
    if since:
        sql += " AND p.year >= ?"
        args.append(since)
    if depth:
        sql += " AND p.depth = ?"
        args.append(depth)
    sql += " ORDER BY bm25(sentences) LIMIT ?"
    args.append(k * 3)
    out, seen = [], set()
    for text, _key, para_id, pmid, pmcid, year, title, paper_depth, score in db.execute(sql, args):
        if text in seen:
            continue
        seen.add(text)
        paragraph = db.execute("SELECT text FROM paragraphs WHERE id=?", (para_id,)).fetchone()[0]
        start = paragraph.find(text)
        if start < 0:
            continue
        lo, hi = max(0, start - WINDOW), min(len(paragraph), start + len(text) + WINDOW)
        out.append({
            "source_type": "pubmed" if pmid else "pmc",
            "source_id": f"PMID:{pmid}" if pmid else pmcid,
            "pmcid": pmcid, "year": year, "title": title, "retrieval_depth": paper_depth,
            "verbatim_quote": text, "source_passage": paragraph[lo:hi].strip(),
            "score": round(-score, 2),
        })
        if len(out) >= k:
            break
    db.close()
    return out


def read(programme_dir: Path, paper_id: str, max_chars: int) -> dict[str, Any]:
    """One paper's text from the index, in reading order, for the few papers a worker must judge in full."""
    db = connect(programme_dir)
    wanted = paper_id.replace("PMID:", "").replace("PMCID:", "").strip()
    paper = db.execute("SELECT key, pmid, pmcid, year, title, depth FROM papers WHERE key=? OR pmid=? OR pmcid=?",
                       (wanted, wanted, wanted.upper())).fetchone()
    if not paper:
        return {"found": False, "hint": "add it first with: passages.py add <dir> <id>"}
    text = [row[0] for row in db.execute("SELECT text FROM paragraphs WHERE key=? ORDER BY id", (paper[0],))]
    db.close()
    body, used = [], 0
    for paragraph in text:
        if body and used + len(paragraph) > max_chars:
            break
        body.append(paragraph)
        used += len(paragraph)
    return {"found": True, "source_id": f"PMID:{paper[1]}" if paper[1] else paper[2], "pmcid": paper[2],
            "year": paper[3], "title": paper[4], "retrieval_depth": paper[5],
            "paragraphs_shown": len(body), "paragraphs_total": len(text), "text": body}


def stats(programme_dir: Path) -> dict[str, Any]:
    db = connect(programme_dir)
    by_depth = dict(db.execute("SELECT depth, COUNT(*) FROM papers GROUP BY depth"))
    by_era = dict(db.execute("SELECT era, COUNT(*) FROM papers GROUP BY era"))
    n_sentences = db.execute("SELECT COUNT(*) FROM sentences").fetchone()[0]
    db.close()
    return {"papers_by_depth": by_depth, "papers_by_era": by_era, "sentences": n_sentences}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("programme_dir", type=Path)
    b.add_argument("--max", type=int, default=80, dest="maximum", help="open-access papers to read in full")
    b.add_argument("--threads", type=int, default=8)
    b.add_argument("--rebuild", action="store_true", help="delete the index first (papers added by hand are lost)")
    a = sub.add_parser("add")
    a.add_argument("programme_dir", type=Path)
    a.add_argument("ids", nargs="+")
    a.add_argument("--threads", type=int, default=8)
    s = sub.add_parser("search")
    s.add_argument("programme_dir", type=Path)
    s.add_argument("query")
    s.add_argument("--k", type=int, default=8)
    s.add_argument("--since", type=int)
    s.add_argument("--depth", choices=["full_text_xml", "abstract"])
    s.add_argument("--all", action="store_true", dest="require_all", help="require every word")
    r = sub.add_parser("read")
    r.add_argument("programme_dir", type=Path)
    r.add_argument("paper_id")
    r.add_argument("--max-chars", type=int, default=24000)
    t = sub.add_parser("stats")
    t.add_argument("programme_dir", type=Path)
    args = parser.parse_args()

    if args.command == "build":
        result: Any = build(args.programme_dir, args.maximum, args.threads, args.rebuild)
    elif args.command == "add":
        result = add(args.programme_dir, args.ids, args.threads)
    elif args.command == "search":
        result = search(args.programme_dir, args.query, args.k, args.since, args.depth, args.require_all)
    elif args.command == "read":
        result = read(args.programme_dir, args.paper_id, args.max_chars)
    else:
        result = stats(args.programme_dir)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
