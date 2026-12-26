"""Standardised, zero-API-key deep literature discovery for NicheCompass Tier 2.

Drop-in open replacement for vendor-specific connectors (such as Undermind) so
the NicheCompass skill runs reproducibly and uniformly across both Claude and
Antigravity/Gemini environments without mixing retrieval sources across a batch.

Algorithm (100% commercial-safe CC0 / public domain, zero external API keys):
  Round 1  Multi-axis, era-stratified seed retrieval across OpenAlex (CC0) and
           Europe PMC covering: (a) ligand-receptor-indication mechanism across
           2024-2026, 2019-2023, and pre-2019; (b) every individual de novo
           add-on gene in the indication; (c) spatial/single-cell atlas studies;
           and (d) explicit direction-opposed / negative / failed / toxicity
           adversarial queries.
  Round 2  1-hop citation-graph snowballing via OpenAlex (backward
           ``referenced_works`` and forward ``cited_by_api_url``) from the top
           seed works, capturing landmark spatial atlases and negative clinical
           trials missed by keyword search due to gene aliases or pathway names.
  Round 3  Deterministic re-ranking, retraction exclusion, era balancing, and
           DOI deduplication -> writes ``discovery_dois.txt`` (one DOI per line,
           fed straight into ``passages.py add``) and ``discovery_manifest.json``
           (full provenance for RO-Crate 1.3).

Usage:
  python3 scripts/batch_25/open_discovery.py <fixture> <programme_dir> [--max-dois 45]
"""

from __future__ import annotations

import argparse
import json
import re
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx

OPENALEX = "https://api.openalex.org/works"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
PROVIDER_ID = "open_citation_graph"
PROVIDER_VERSION = "1.0.0"

HEADERS = {
    "User-Agent": "NicheCompass-Tier2-OpenDiscovery/1.0 (mailto:nichecompass-agent@users.noreply.github.com)"
}

ERAS: list[tuple[str, int, int]] = [
    ("2024_2026", 2024, 2026),
    ("2019_2023", 2019, 2023),
    ("pre_2019", 1990, 2018),
]

ADVERSARIAL_TERMS = (
    "failed",
    "terminated",
    "toxicity",
    "adverse",
    "redundant",
    "contradictory",
    "paradoxical",
    "no benefit",
    "resistance",
    "opposite",
)


def clean_doi(raw: str | None) -> str | None:
    """Normalise a DOI URL or prefixed string to a bare DOI."""
    if not raw:
        return None
    s = str(raw).strip()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s, flags=re.IGNORECASE)
    s = re.sub(r"^doi:\s*", "", s, flags=re.IGNORECASE)
    s = s.strip().rstrip(".")
    if not s.startswith("10.") or "/" not in s:
        return None
    return s


def era_of(year: int | None) -> str:
    if year is None:
        return "unknown"
    if year >= 2024:
        return "2024_2026"
    if year >= 2019:
        return "2019_2023"
    return "pre_2019"


def _indication_terms(disease_label: str) -> tuple[str, list[str]]:
    dl = disease_label.lower()
    if "breast" in dl:
        return "breast cancer", ["breast", "mammary", "tnbc", "her2", "carcinoma"]
    if "lung" in dl or "nsclc" in dl:
        return "non-small cell lung cancer", ["lung", "nsclc", "luad", "lusc", "adenocarcinoma", "squamous"]
    return disease_label, [w for w in re.findall(r"[a-z]{4,}", dl)]


def load_brief(fixture_path: Path, programme_dir: Path) -> dict[str, Any]:
    brief_path = programme_dir / "research_brief.json"
    if brief_path.exists():
        return json.loads(brief_path.read_text(encoding="utf-8"))
    fx = json.loads(fixture_path.read_text(encoding="utf-8"))
    gp = fx["gene_programmes"][0]
    ligs = [g["symbol"] for g in gp["prior_masked_genes"] if "ligand" in g.get("nichecompass_role", "")]
    recs = [g["symbol"] for g in gp["prior_masked_genes"] if "receptor" in g.get("nichecompass_role", "")]
    down_prior = [g["symbol"] for g in gp["prior_masked_genes"] if g["symbol"] not in ligs and g["symbol"] not in recs]
    down_dn = [g["symbol"] for g in gp["de_novo_addon_genes"]]
    return {
        "programme_name": gp["programme_name"],
        "disease_label": fx["niche_metadata"]["disease_indication"]["label"],
        "sender_cell_type": gp["candidate_sender_cell_type"],
        "receiver_cell_type": gp["candidate_receiver_cell_type"],
        "mediating_ligands": ligs or [g["symbol"] for g in gp["prior_masked_genes"][:1]],
        "mediating_receptors": recs or [g["symbol"] for g in gp["prior_masked_genes"][1:2]],
        "downstream_prior_targets": down_prior,
        "downstream_de_novo_targets": down_dn,
    }


def build_query_plan(brief: dict[str, Any]) -> list[dict[str, Any]]:
    """Build deterministic 4-axis query plan from a programme brief."""
    disease, _ = _indication_terms(brief.get("disease_label", ""))
    ligs = [g for g in brief.get("mediating_ligands", []) if g]
    recs = [g for g in brief.get("mediating_receptors", []) if g]
    dn = [g for g in brief.get("downstream_de_novo_targets", []) if g]
    core_pair = " ".join((ligs[:2] + recs[:2])[:3]) or brief.get("programme_name", "")

    plan: list[dict[str, Any]] = []
    # Axis 1: Era-stratified core mechanism
    for era_name, y0, y1 in ERAS:
        plan.append({
            "axis": "mechanism",
            "era": era_name,
            "y0": y0,
            "y1": y1,
            "oa_query": f"{core_pair} {disease}",
            "epmc_query": f'({ " OR ".join(f"{g}" for g in (ligs[:2] + recs[:2])) }) AND "{disease}" AND (PUB_YEAR:[{y0} TO {y1}])',
        })
    # Axis 2: Every de novo add-on gene in indication
    for gene in dn[:5]:
        plan.append({
            "axis": "de_novo_gene",
            "gene": gene,
            "era": "all",
            "y0": 2015,
            "y1": 2026,
            "oa_query": f"{gene} {disease}",
            "epmc_query": f'"{gene}" AND "{disease}" AND (PUB_YEAR:[2015 TO 2026])',
        })
    # Axis 3: Spatial / single-cell orthogonal atlas corroboration
    spatial_genes = (ligs[:1] + recs[:1] + dn[:2])[:3]
    plan.append({
        "axis": "spatial_atlas",
        "era": "2020_2026",
        "y0": 2020,
        "y1": 2026,
        "oa_query": f'{" ".join(spatial_genes)} {disease} spatial transcriptomics single-cell',
        "epmc_query": f'({ " OR ".join(spatial_genes) }) AND "{disease}" AND ("spatial transcriptomics" OR "single-cell" OR Xenium OR CosMx OR Visium) AND (PUB_YEAR:[2020 TO 2026])',
    })
    # Axis 4: Direction-opposed / adversarial / safety / redundancy
    plan.append({
        "axis": "adversarial",
        "era": "all",
        "y0": 2010,
        "y1": 2026,
        "oa_query": f"{core_pair} {disease} toxicity failed resistance contradictory redundant",
        "epmc_query": f'({ " OR ".join(f"{g}" for g in (ligs[:1] + recs[:1])) }) AND "{disease}" AND (failed OR terminated OR toxicity OR redundant OR contradictory OR paradoxical OR resistance)',
    })
    return plan


def _get_json(client: httpx.Client, url: str, params: dict[str, Any], tries: int = 3) -> dict[str, Any] | None:
    for attempt in range(tries):
        try:
            r = client.get(url, params=params, headers=HEADERS)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.0 * (attempt + 1))
                continue
            return None
        except Exception:
            time.sleep(0.8 * (attempt + 1))
    return None


def score_candidate(cand: dict[str, Any], brief: dict[str, Any]) -> float:
    """Deterministic relevance + evidence-depth score for ranking candidate DOIs."""
    text = f"{cand.get('title', '')} {cand.get('abstract', '')}".lower()
    _, ind_tokens = _indication_terms(brief.get("disease_label", ""))
    ligs = [g.lower() for g in brief.get("mediating_ligands", [])]
    recs = [g.lower() for g in brief.get("mediating_receptors", [])]
    dn = [g.lower() for g in brief.get("downstream_de_novo_targets", [])]

    score = 0.0
    if any(tok in text for tok in ind_tokens):
        score += 3.0
    lig_hits = sum(1 for g in ligs if re.search(rf"\b{re.escape(g)}\b", text))
    rec_hits = sum(1 for g in recs if re.search(rf"\b{re.escape(g)}\b", text))
    dn_hits = sum(1 for g in dn if re.search(rf"\b{re.escape(g)}\b", text))
    score += min(4.0, lig_hits * 2.0) + min(4.0, rec_hits * 2.0) + min(5.0, dn_hits * 2.5)

    if any(k in text for k in ("spatial", "xenium", "cosmx", "visium", "single-cell", "scrna")):
        score += 2.0
    if any(k in text for k in ADVERSARIAL_TERMS):
        score += 1.5
    if cand.get("is_oa"):
        score += 1.5
    if cand.get("origin") == "snowball":
        score += 0.5
    if cand.get("axis") == "de_novo_gene" and dn_hits > 0:
        score += 1.5
    if cand.get("is_review"):
        score -= 4.0
    yr = cand.get("year") or 0
    if yr >= 2024:
        score += 1.2
    elif yr >= 2019:
        score += 0.6
    return round(score, 3)


def select_balanced_dois(candidates: list[dict[str, Any]], max_dois: int = 45) -> list[dict[str, Any]]:
    """Select up to max_dois with deterministic era and axis balance."""
    ranked = sorted(
        candidates,
        key=lambda c: (-float(c["score"]), -(int(c.get("year") or 0)), str(c["doi"])),
    )
    selected: list[dict[str, Any]] = []
    seen: set[str] = set()

    def take(pred, limit: int) -> None:
        count = 0
        for c in ranked:
            if len(selected) >= max_dois or count >= limit:
                break
            if c["doi"] in seen or not pred(c):
                continue
            seen.add(c["doi"])
            selected.append(c)
            count += 1

    # Guarantee proportional representation across adversarial, spatial, de novo, and all three eras
    take(lambda c: c.get("axis") == "adversarial", max(2, round(max_dois * 0.18)))
    take(lambda c: c.get("axis") == "spatial_atlas", max(2, round(max_dois * 0.14)))
    take(lambda c: c.get("axis") == "de_novo_gene", max(2, round(max_dois * 0.28)))
    take(lambda c: c.get("era") == "2024_2026", max(1, round(max_dois * 0.20)))
    take(lambda c: c.get("era") == "2019_2023", max(1, round(max_dois * 0.12)))
    take(lambda c: c.get("era") == "pre_2019", max(1, round(max_dois * 0.08)))
    # Fill remaining slots by highest deterministic score
    take(lambda c: True, max_dois)
    return selected[:max_dois]


def run_open_discovery(
    fixture_path: Path,
    programme_dir: Path,
    max_dois: int = 45,
    snowball_seeds: int = 6,
) -> dict[str, Any]:
    """Execute 3-round open citation-graph discovery and write standardised outputs."""
    programme_dir.mkdir(parents=True, exist_ok=True)
    brief = load_brief(fixture_path, programme_dir)
    plan = build_query_plan(brief)

    by_doi: dict[str, dict[str, Any]] = {}
    seed_oa_works: list[dict[str, Any]] = []

    def upsert(doi_raw: str | None, item: dict[str, Any]) -> None:
        doi = clean_doi(doi_raw)
        if not doi:
            return
        if item.get("is_retracted"):
            return
        if doi not in by_doi:
            by_doi[doi] = {**item, "doi": doi, "era": era_of(item.get("year"))}
        else:
            existing = by_doi[doi]
            existing["is_oa"] = bool(existing.get("is_oa") or item.get("is_oa"))
            if not existing.get("abstract") and item.get("abstract"):
                existing["abstract"] = item["abstract"]

    with httpx.Client(timeout=45, follow_redirects=True) as client:
        # Round 1: Multi-axis OpenAlex + Europe PMC seed search
        for step in plan:
            oa_params = {
                "search": step["oa_query"],
                "filter": f"publication_year:{step['y0']}-{step['y1']},is_retracted:false,type:article",
                "per-page": 10,
                "select": "id,doi,title,publication_year,open_access,cited_by_count,referenced_works,cited_by_api_url,is_retracted,type",
            }
            oa_resp = _get_json(client, OPENALEX, oa_params)
            if oa_resp:
                for w in oa_resp.get("results", []):
                    rec = {
                        "oa_id": w.get("id", ""),
                        "title": w.get("title") or "",
                        "year": w.get("publication_year"),
                        "is_oa": bool((w.get("open_access") or {}).get("is_oa")),
                        "cited_by_count": int(w.get("cited_by_count") or 0),
                        "is_retracted": bool(w.get("is_retracted")),
                        "is_review": (w.get("type") or "") == "review",
                        "axis": step["axis"],
                        "origin": "openalex_seed",
                        "referenced_works": (w.get("referenced_works") or [])[:15],
                        "cited_by_api_url": w.get("cited_by_api_url") or "",
                    }
                    upsert(w.get("doi"), rec)
                    if rec["oa_id"] and clean_doi(w.get("doi")):
                        seed_oa_works.append({**rec, "doi": clean_doi(w.get("doi"))})

            epmc_params = {
                "query": f"{step['epmc_query']} NOT REVIEW[PT]",
                "format": "json",
                "pageSize": 8,
                "resultType": "core",
            }
            epmc_resp = _get_json(client, EPMC, epmc_params)
            if epmc_resp:
                for r in (epmc_resp.get("resultList") or {}).get("result", []):
                    yr_raw = r.get("pubYear")
                    yr = int(yr_raw) if str(yr_raw or "").isdigit() else None
                    upsert(
                        r.get("doi"),
                        {
                            "title": r.get("title") or "",
                            "abstract": r.get("abstractText") or "",
                            "year": yr,
                            "is_oa": r.get("isOpenAccess") == "Y" or bool(r.get("pmcid")),
                            "is_retracted": False,
                            "is_review": False,
                            "axis": step["axis"],
                            "origin": "epmc_seed",
                        },
                    )
            time.sleep(0.12)

        seed_count = len(by_doi)

        # Round 2: 1-hop OpenAlex citation-graph snowballing from top seeds
        for s in seed_oa_works:
            s["score"] = score_candidate(s, brief)
        top_seeds = sorted(seed_oa_works, key=lambda x: (-x["score"], -x.get("cited_by_count", 0)))[:snowball_seeds]

        # Backward references (batched by OpenAlex IDs)
        ref_ids: list[str] = []
        for s in top_seeds:
            for rid in s.get("referenced_works", [])[:6]:
                short_id = rid.rsplit("/", 1)[-1]
                if short_id not in ref_ids:
                    ref_ids.append(short_id)
        if ref_ids:
            ref_filter = "|".join(ref_ids[:25])
            back_resp = _get_json(
                client,
                OPENALEX,
                {
                    "filter": f"openalex:{ref_filter},is_retracted:false",
                    "per-page": 25,
                    "select": "doi,title,publication_year,open_access,is_retracted,type",
                },
            )
            if back_resp:
                for w in back_resp.get("results", []):
                    upsert(
                        w.get("doi"),
                        {
                            "title": w.get("title") or "",
                            "year": w.get("publication_year"),
                            "is_oa": bool((w.get("open_access") or {}).get("is_oa")),
                            "is_retracted": bool(w.get("is_retracted")),
                            "is_review": (w.get("type") or "") == "review",
                            "axis": "citation_backward",
                            "origin": "snowball",
                        },
                    )

        # Forward citations on top 3 seeds
        for s in top_seeds[:3]:
            c_url = s.get("cited_by_api_url")
            if not c_url:
                continue
            fwd_resp = _get_json(
                client,
                c_url,
                {
                    "per-page": 8,
                    "sort": "cited_by_count:desc",
                    "select": "doi,title,publication_year,open_access,is_retracted,type",
                },
            )
            if fwd_resp:
                for w in fwd_resp.get("results", []):
                    upsert(
                        w.get("doi"),
                        {
                            "title": w.get("title") or "",
                            "year": w.get("publication_year"),
                            "is_oa": bool((w.get("open_access") or {}).get("is_oa")),
                            "is_retracted": bool(w.get("is_retracted")),
                            "is_review": (w.get("type") or "") == "review",
                            "axis": "citation_forward",
                            "origin": "snowball",
                        },
                    )
            time.sleep(0.1)

    snowball_count = len(by_doi) - seed_count

    # Round 3: Deterministic scoring, era-balanced selection, and output
    scored = []
    for c in by_doi.values():
        c["score"] = score_candidate(c, brief)
        if c["score"] > 0:
            scored.append(c)

    selected = select_balanced_dois(scored, max_dois=max_dois)
    dois = [c["doi"] for c in selected]
    era_counts: dict[str, int] = {}
    for c in selected:
        era_counts[c["era"]] = era_counts.get(c["era"], 0) + 1

    (programme_dir / "discovery_dois.txt").write_text("\n".join(dois) + ("\n" if dois else ""), encoding="utf-8")
    manifest = {
        "provider": PROVIDER_ID,
        "provider_version": PROVIDER_VERSION,
        "licence": "OpenAlex (CC0) + Europe PMC (public)",
        "generated_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "programme_name": brief.get("programme_name", programme_dir.name),
        "queries_executed": len(plan),
        "seed_candidates": seed_count,
        "snowball_candidates": snowball_count,
        "selected_dois": len(dois),
        "era_counts": era_counts,
        "records": [
            {
                "doi": c["doi"],
                "title": c.get("title", ""),
                "year": c.get("year"),
                "era": c.get("era"),
                "axis": c.get("axis"),
                "origin": c.get("origin"),
                "is_oa": bool(c.get("is_oa")),
                "score": c.get("score"),
            }
            for c in selected
        ],
    }
    (programme_dir / "discovery_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return {
        "programme": programme_dir.name,
        "provider": PROVIDER_ID,
        "seed_candidates": seed_count,
        "snowball_candidates": snowball_count,
        "selected_dois": len(dois),
        "era_counts": era_counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("programme_dir", type=Path)
    parser.add_argument("--max-dois", type=int, default=45)
    args = parser.parse_args()
    res = run_open_discovery(args.fixture, args.programme_dir, max_dois=args.max_dois)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
