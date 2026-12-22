"""Europe PMC full text, as paragraphs, and an exact quote checker.

Library use:  from fulltext import paragraphs, find_quote
Command line: python3 -I scripts/batch_25/fulltext.py <PMCID|PMID> "<quote>"

The checker answers one question: does this quote occur in the paper, and if
so what is the exact source text and the passage around it. Typographic
differences (curly quotes, dashes, non-breaking spaces, repeated whitespace)
are forgiven when matching, but the substring and passage returned are always
the paper's own characters, so a worker can copy both into a claim and the
verbatim verifier will pass for the right reason.
"""

from __future__ import annotations

import json
import re
import sys
import threading
import time
import xml.etree.ElementTree as ET

import httpx

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
_TYPO = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                       "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u00a0": " "})


def _get(url: str, params: dict | None = None) -> httpx.Response | None:
    for attempt in range(3):
        try:
            response = httpx.get(url, params=params, timeout=60, follow_redirects=True)
            if response.status_code == 200:
                return response
            if response.status_code in (404, 400):
                return None
        except httpx.HTTPError:
            pass
        time.sleep(2 * (attempt + 1))
    return None


def resolve_pmcid(identifier: str) -> tuple[str | None, str | None]:
    """Return (pmcid, pmid) for a PMCID or a PMID, with or without a prefix."""
    identifier = identifier.replace("PMID:", "").replace("PMCID:", "").strip()
    if identifier.upper().startswith("PMC"):
        return identifier.upper(), None
    response = _get(f"{EPMC}/search", {"query": f"EXT_ID:{identifier} AND SRC:MED",
                                       "format": "json", "resultType": "lite"})
    hits = response.json().get("resultList", {}).get("result", []) if response else []
    return (hits[0].get("pmcid") if hits else None), identifier


NCBI = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
_ncbi_lock = threading.Lock()
_ncbi_last = [0.0]
NCBI_GAP = 0.4  # seconds between requests; NCBI allows three a second without a key


def _ncbi_wait() -> None:
    with _ncbi_lock:
        gap = NCBI_GAP - (time.monotonic() - _ncbi_last[0])
        if gap > 0:
            time.sleep(gap)
        _ncbi_last[0] = time.monotonic()


def parse_jats(xml_text: str) -> list[str]:
    """Abstract and body paragraphs of one JATS article, each a single clean line."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    out: list[str] = []
    for parent in list(root.iter("abstract")) + list(root.iter("body")):
        for p in parent.iter("p"):
            text = re.sub(r"\s+", " ", "".join(p.itertext())).strip()
            if text and (not out or out[-1] != text):
                out.append(text)
    return out


def _pmcid_of(article: ET.Element) -> str | None:
    for node in article.iter("article-id"):
        if node.get("pub-id-type") in ("pmcid", "pmc", "pmcaid"):
            value = (node.text or "").strip()
            return value if value.upper().startswith("PMC") else f"PMC{value}"
    return None


def paragraphs_many(pmcids: list[str], batch: int = 20) -> dict[str, list[str]]:
    """Full text for many PMCIDs: NCBI efetch in batches (fast), Europe PMC for any it misses."""
    found: dict[str, list[str]] = {}
    for i in range(0, len(pmcids), batch):
        chunk = pmcids[i:i + batch]
        _ncbi_wait()
        response = _get(NCBI, {"db": "pmc", "id": ",".join(c.replace("PMC", "") for c in chunk), "retmode": "xml"})
        if response is None:
            continue
        try:
            root = ET.fromstring(response.text)
        except ET.ParseError:
            continue
        for article in root.iter("article"):
            pmcid = _pmcid_of(article)
            if pmcid:
                text = parse_jats(ET.tostring(article, encoding="unicode"))
                if len(text) >= 5:
                    found[pmcid] = text
    return found


def paragraphs(pmcid: str) -> list[str]:
    """Body paragraphs and the abstract of a PMC paper: NCBI first, Europe PMC as the fallback."""
    got = paragraphs_many([pmcid]).get(pmcid.upper())
    if got:
        return got
    response = _get(f"{EPMC}/{pmcid}/fullTextXML")
    if response is None or not response.text.strip():
        return []
    return parse_jats(response.text)


def _normalise(text: str) -> tuple[str, list[int]]:
    """Normalised text plus, for each normalised character, its index in the original."""
    chars, index, previous_space = [], [], False
    for i, char in enumerate(text.translate(_TYPO)):
        if char.isspace():
            if previous_space:
                continue
            char, previous_space = " ", True
        else:
            previous_space = False
        chars.append(char)
        index.append(i)
    return "".join(chars), index


def find_quote(paragraph_list: list[str], quote: str, window: int = 350) -> dict | None:
    wanted, _ = _normalise(quote.strip())
    for paragraph in paragraph_list:
        normal, index = _normalise(paragraph)
        position = normal.find(wanted)
        if position < 0:
            continue
        start, end = index[position], index[position + len(wanted) - 1] + 1
        lo, hi = max(0, start - window), min(len(paragraph), end + window)
        return {"verbatim_quote": paragraph[start:end],
                "source_passage": paragraph[lo:hi].strip(),
                "exact_as_given": paragraph[start:end] == quote.strip()}
    return None


def main() -> None:
    identifier, quote = sys.argv[1], sys.argv[2]
    pmcid, pmid = resolve_pmcid(identifier)
    if not pmcid:
        print(json.dumps({"found": False, "reason": "no PMC full text; check the abstract instead"}))
        return
    hit = find_quote(paragraphs(pmcid), quote)
    if hit is None:
        print(json.dumps({"found": False, "pmcid": pmcid, "reason": "quote not in the full text"}))
        return
    print(json.dumps({"found": True, "pmcid": pmcid, "retrieval_depth": "full_text_xml", **hit}, ensure_ascii=False))


if __name__ == "__main__":
    main()
