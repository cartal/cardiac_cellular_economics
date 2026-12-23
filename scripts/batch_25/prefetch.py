"""Deterministic prefetch for one programme: the mechanical half of Tier 2.

Everything here is a lookup or a filter, so it costs no model tokens. A research
worker then judges direction, independence and attribution over curated
material instead of paging through whole records and re-deriving edge tables.

Writes <programme_dir>/prefetch.json with six sections:

  omnipath_edges   curated ligand to receptor and receptor to downstream edges
                   from the local OmniPath interaction table (licence pinned to
                   commercial when it was fetched), with curation effort and
                   references
  signor_edges     SIGNOR 4.0 edges among the programme genes, with the signed
                   effect, PMID, SIGNOR id and its curated sentence
  opentargets      per gene: tractability buckets, clinical candidates (with
                   the ones in the programme's indication marked) and safety liabilities
  trials           ClinicalTrials.gov v2 terminated, withdrawn and suspended
                   trials in the programme's indication, kept only when a programme gene or one
                   of its Open Targets drugs appears in the title or
                   interventions; every record carries a ready verbatim quote
  literature       Europe PMC primary-study candidates per gene and era
                   (2024 to 2026, 2019 to 2023, before 2019), reviews excluded,
                   with abstract, open-access flag and PMCID
  passages         sentence windows containing programme genes, extracted from
                   the full text of the strongest open-access candidates, each
                   with the exact sentence text so a quote is a true substring

Usage:
  python3 scripts/batch_25/prefetch.py <fixture> <programme_dir> <omnipath_tsv>
"""

from __future__ import annotations

import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fulltext import paragraphs_many  # noqa: E402

OT = "https://api.platform.opentargets.org/api/v4/graphql"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
CTGOV = "https://clinicaltrials.gov/api/v2/studies"
SIGNOR = "https://signor.uniroma2.it/getData.php"

ERAS = {"2024_2026": (2024, 2026), "2019_2023": (2019, 2023), "pre_2019": (1990, 2018)}
PER_GENE_PER_ERA = 6
MAX_FULLTEXT_PAPERS = 10
MAX_PASSAGES_PER_PAPER = 6

CELL_WORDS = re.compile(
    r"\b(fibroblast|macrophage|tumou?r cell|epitheli|endotheli|T cell|lymphocyte|"
    r"neutrophil|stroma|niche|spatial|single-cell|xenium|cosmx|visium|"
    r"co-?localis|co-?localiz|express)\w*",
    re.IGNORECASE,
)

client = httpx.Client(timeout=90, follow_redirects=True)


def get(url: str, params: dict[str, Any] | None = None, tries: int = 3) -> httpx.Response | None:
    for attempt in range(tries):
        try:
            response = client.get(url, params=params)
            if response.status_code == 200:
                return response
            if response.status_code in {429, 500, 502, 503}:
                time.sleep(2 * (attempt + 1))
                continue
            return None
        except httpx.HTTPError:
            time.sleep(2 * (attempt + 1))
    return None


def post_json(url: str, payload: dict[str, Any], tries: int = 3) -> dict[str, Any] | None:
    for attempt in range(tries):
        try:
            response = client.post(url, json=payload)
            if response.status_code == 200:
                return response.json()
            time.sleep(2 * (attempt + 1))
        except httpx.HTTPError:
            time.sleep(2 * (attempt + 1))
    return None


# --------------------------------------------------------------------------- OmniPath
def omnipath_edges(brief: dict[str, Any], omnipath_tsv: Path) -> dict[str, Any]:
    import csv

    ligands = set(brief["mediating_ligands"])
    receptors = set(brief["mediating_receptors"])
    downstream = set(brief["downstream_prior_targets"]) | set(brief["downstream_de_novo_targets"])
    genes = ligands | receptors | downstream

    def parts(symbol: str) -> set[str]:
        return {p for p in re.split(r"[_:]", symbol.removeprefix("COMPLEX:")) if p}

    rows: list[dict[str, Any]] = []
    uniprot: dict[str, str] = {}
    with omnipath_tsv.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            a, b = row["source_genesymbol"], row["target_genesymbol"]
            for symbol, uid in ((a, row["source"]), (b, row["target"])):
                if symbol in genes and not uid.startswith("COMPLEX"):
                    uniprot.setdefault(symbol, uid)
            if parts(a) & ligands and parts(b) & receptors:
                kind = "ligand_to_receptor"
            elif parts(a) & receptors and parts(b) & downstream:
                kind = "receptor_to_downstream"
            elif parts(a) & ligands and parts(b) & downstream:
                kind = "ligand_to_downstream"
            else:
                continue
            rows.append(
                {
                    "kind": kind,
                    "source": a,
                    "target": b,
                    "is_stimulation": row["is_stimulation"] == "True",
                    "is_inhibition": row["is_inhibition"] == "True",
                    "curation_effort": int(row["curation_effort"] or 0),
                    "resources": row["sources"],
                    "references": row["references"].split(";")[:6],
                }
            )
    return {"edges": rows, "uniprot": uniprot, "licence": "OmniPath, license=commercial"}


# --------------------------------------------------------------------------- SIGNOR
SIGNOR_COLS = [
    "entity_a", "type_a", "id_a", "db_a", "entity_b", "type_b", "id_b", "db_b", "effect",
    "mechanism", "residue", "sequence", "tax", "cell", "tissue", "modulator_complex",
    "target_complex", "mod_a", "mod_b", "modulator_a", "modulator_b", "pmid", "direct",
    "notes", "annotator", "sentence", "signor_id", "score",
]


def signor_edges(brief: dict[str, Any], uniprot: dict[str, str]) -> list[dict[str, Any]]:
    genes = set(brief["mediating_ligands"]) | set(brief["mediating_receptors"])
    genes |= set(brief["downstream_prior_targets"]) | set(brief["downstream_de_novo_targets"])
    seeds = [g for g in (brief["mediating_ligands"] + brief["mediating_receptors"]) if g in uniprot]

    def fetch(symbol: str) -> list[dict[str, Any]]:
        response = get(SIGNOR, {"organism": 9606, "id": uniprot[symbol]})
        if response is None:
            return []
        edges = []
        for line in response.text.splitlines():
            cols = line.split("\t")
            if len(cols) < len(SIGNOR_COLS) - 1:
                continue
            record = dict(zip(SIGNOR_COLS, cols, strict=False))
            if record["entity_a"] in genes and record["entity_b"] in genes:
                edges.append(
                    {
                        "source": record["entity_a"],
                        "target": record["entity_b"],
                        "effect": record["effect"],
                        "mechanism": record["mechanism"],
                        "cell": record["cell"],
                        "pmid": record["pmid"],
                        "signor_id": record["signor_id"],
                        "sentence": record["sentence"],
                    }
                )
        return edges

    with ThreadPoolExecutor(4) as pool:
        collected = [e for batch in pool.map(fetch, seeds) for e in batch]
    seen: set[str] = set()
    unique = []
    for edge in collected:
        if edge["signor_id"] not in seen:
            seen.add(edge["signor_id"])
            unique.append(edge)
    return unique


# --------------------------------------------------------------------------- Open Targets
OT_QUERY = """query($id:String!){target(ensemblId:$id){
  approvedSymbol approvedName synonyms{label source}
  tractability{modality label value}
  drugAndClinicalCandidates{count rows{id maxClinicalStage drug{id name}
    diseases{diseaseFromSource disease{id name}}}}
  safetyLiabilities{event datasource}}}"""


PROFILES = {
    "breast": {
        "label": "breast cancer",
        "europepmc": '("breast cancer" OR "breast carcinoma" OR "breast tumour" OR "breast tumor")',
        "ct": "breast cancer", "match": ("breast",),
    },
    "lung": {
        "label": "non-small cell lung cancer",
        "europepmc": ('("non-small cell lung cancer" OR "non-small cell lung carcinoma" OR NSCLC '
                      'OR "lung adenocarcinoma" OR "lung squamous cell carcinoma")'),
        "ct": "non-small cell lung cancer", "match": ("lung",),
    },
    # Steele 2026 skin niches. Two niches are enriched in both diseases, so the
    # combined profile searches both and matches either.
    "atopic_dermatitis_and_psoriasis": {
        "label": "atopic dermatitis and psoriasis",
        "europepmc": ('("atopic dermatitis" OR "atopic eczema" OR psoriasis OR '
                      '"psoriasis vulgaris" OR "plaque psoriasis")'),
        "ct": "atopic dermatitis OR psoriasis",
        "match": ("atopic", "eczema", "psoria"),
    },
    "atopic_dermatitis": {
        "label": "atopic dermatitis",
        "europepmc": '("atopic dermatitis" OR "atopic eczema")',
        "ct": "atopic dermatitis", "match": ("atopic", "eczema"),
    },
    "psoriasis": {
        "label": "psoriasis",
        "europepmc": '(psoriasis OR "psoriasis vulgaris" OR "plaque psoriasis")',
        "ct": "psoriasis", "match": ("psoria",),
    },
}


def profile(brief: dict[str, Any]) -> dict[str, Any]:
    """The disease the programme is about, from the sealed brief. No silent default."""
    label = brief["disease_label"].lower()
    if ("atopic" in label or "eczema" in label) and "psoria" in label:
        return PROFILES["atopic_dermatitis_and_psoriasis"]
    for key, wanted in (
        ("lung", "lung"),
        ("breast", "breast"),
        ("atopic_dermatitis", "atopic"),
        ("atopic_dermatitis", "eczema"),
        ("psoriasis", "psoria"),
    ):
        if wanted in label:
            return PROFILES[key]
    raise ValueError(f"no prefetch disease profile for {brief['disease_label']!r}")


def opentargets(brief: dict[str, Any], ensembl: dict[str, str]) -> dict[str, Any]:
    prof = profile(brief)
    genes = list(dict.fromkeys(
        brief["mediating_ligands"] + brief["mediating_receptors"]
        + brief["downstream_prior_targets"] + brief["downstream_de_novo_targets"]
    ))

    def one(symbol: str) -> tuple[str, dict[str, Any]]:
        eid = ensembl.get(symbol, "")
        if not eid:
            return symbol, {"error": "no Ensembl id in the fixture"}
        payload = post_json(OT, {"query": OT_QUERY, "variables": {"id": eid}})
        target = ((payload or {}).get("data") or {}).get("target")
        if not target:
            return symbol, {"error": "Open Targets returned nothing"}
        buckets: dict[str, list[str]] = {}
        for item in target.get("tractability") or []:
            if item["value"]:
                buckets.setdefault(item["modality"], []).append(item["label"])
        clinical = []
        for row in ((target.get("drugAndClinicalCandidates") or {}).get("rows") or []):
            diseases = [
                (d.get("disease") or {}).get("name") or d.get("diseaseFromSource") or ""
                for d in (row.get("diseases") or [])
            ]
            clinical.append(
                {
                    "drug": (row.get("drug") or {}).get("name"),
                    "stage": row.get("maxClinicalStage"),
                    "in_indication": any(m in d.lower() for m in prof["match"] for d in diseases),
                    "diseases": diseases[:6],
                }
            )
        aliases = []
        for syn in target.get("synonyms") or []:
            label = (syn.get("label") or "").strip()
            if (label and label.upper() != symbol.upper() and " " not in label and 2 <= len(label) <= 12
                    and syn.get("source") in ("HGNC", "uniprot") and label not in aliases):
                aliases.append(label)
        return symbol, {
            "ensembl_id": eid,
            "approved_name": target.get("approvedName"),
            "aliases": aliases[:8],
            "tractability_true": buckets,
            "n_clinical_candidates": len(clinical),
            "clinical_candidates": clinical[:40],
            "safety_liabilities": sorted({s["event"] for s in (target.get("safetyLiabilities") or []) if s.get("event")}),
        }

    with ThreadPoolExecutor(5) as pool:
        return dict(pool.map(one, genes))


# --------------------------------------------------------------------------- ClinicalTrials.gov
def trials(brief: dict[str, Any], ot: dict[str, Any]) -> list[dict[str, Any]]:
    prof = profile(brief)
    genes = list(dict.fromkeys(brief["mediating_ligands"] + brief["mediating_receptors"]
                               + brief["downstream_prior_targets"] + brief["downstream_de_novo_targets"]))
    drugs: dict[str, str] = {}
    for symbol, info in ot.items():
        for cand in info.get("clinical_candidates", []):
            if cand.get("drug"):
                drugs[cand["drug"].lower()] = symbol

    def one(symbol: str) -> list[dict[str, Any]]:
        response = get(CTGOV, {
            "query.cond": prof["ct"], "query.intr": symbol,
            "filter.overallStatus": "TERMINATED,WITHDRAWN,SUSPENDED",
            "pageSize": 100, "format": "json"})
        return (response.json().get("studies", []) if response is not None else [])

    with ThreadPoolExecutor(4) as pool:
        batches = list(pool.map(one, genes))

    found: dict[str, dict[str, Any]] = {}
    for symbol, studies in zip(genes, batches, strict=True):
        for study in studies:
            proto = study.get("protocolSection", {})
            ident = proto.get("identificationModule", {})
            nct = ident.get("nctId")
            if not nct or nct in found:
                continue
            arms = proto.get("armsInterventionsModule", {})
            names = [i.get("name", "") for i in arms.get("interventions", [])]
            title = ident.get("briefTitle", "")
            haystack = " ".join([title, ident.get("officialTitle", ""), *names]).lower()
            matched_gene = re.search(rf"(?<![A-Za-z0-9]){re.escape(symbol)}(?![A-Za-z0-9])", " ".join([title, *names]), re.IGNORECASE)
            matched_drug = next((d for d in drugs if d in haystack), None)
            # A trial reached this loop because ClinicalTrials.gov's own
            # intervention index matched it to this gene, which already resolves
            # drug names to their targets. Dropping it because the gene symbol is
            # absent from the title discards exactly the mechanism-matched
            # trials that matter: a CCR4 antagonist trial is titled by its
            # compound code, not by CCR4. The registry match is therefore kept
            # and recorded, with the literal title or drug match as a stronger tag.
            if matched_gene:
                matched_on = f"gene {symbol} in title or interventions"
            elif matched_drug:
                matched_on = f"drug {matched_drug} ({drugs[matched_drug]})"
            else:
                matched_on = f"registry intervention index for {symbol}"
            status = proto.get("statusModule", {})
            why = status.get("whyStopped", "Reason not specified in registry.")
            overall = status.get("overallStatus", "")
            found[nct] = {
                "nct_id": nct,
                "title": title,
                "status": overall,
                "why_stopped": why,
                "start": (status.get("startDateStruct") or {}).get("date"),
                "enrolment": (proto.get("designModule", {}).get("enrollmentInfo") or {}).get("count"),
                "interventions": names,
                "matched_on": matched_on,
                "source_passage": (f"ClinicalTrials.gov registry record {nct} ({title}): "
                                   f"overallStatus={overall}. whyStopped: {why}"),
                "quote": f"overallStatus={overall}. whyStopped: {why}",
            }
    return sorted(found.values(), key=lambda t: t["nct_id"])


# --------------------------------------------------------------------------- literature
def strip_tags(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


def literature(brief: dict[str, Any], ot: dict[str, Any]) -> list[dict[str, Any]]:
    extra: list[str] = []
    if "MEBOCOST" in brief["prior_mask"]:
        # A metabolite programme: the "ligands" are enzymes, the sensors sit in the downstream list,
        # and the metabolite itself (the start of the programme name) is what papers actually discuss.
        extra = [brief["programme_name"].split("_metabolite")[0], *brief["downstream_prior_targets"][:6]]
    genes = list(dict.fromkeys(brief["mediating_ligands"] + brief["mediating_receptors"] + extra))
    disease = profile(brief)["europepmc"]
    jobs = [(g, era, lo, hi) for g in genes for era, (lo, hi) in ERAS.items()]

    def one(job: tuple[str, str, int, int]) -> list[dict[str, Any]]:
        gene, era, lo, hi = job
        names = [gene, *(ot.get(gene, {}).get("aliases") or [])[:3]]
        gene_clause = "(" + " OR ".join(f'"{n}"' for n in names) + ")"
        query = (f'{gene_clause} AND {disease} AND PUB_YEAR:[{lo} TO {hi}] '
                 'AND (SRC:MED OR SRC:PMC) AND NOT PUB_TYPE:"review"')
        response = get(f"{EPMC}/search", {"query": query, "resultType": "core",
                                          "pageSize": PER_GENE_PER_ERA, "format": "json"})
        if response is None:
            return []
        out = []
        for hit in response.json().get("resultList", {}).get("result", []):
            out.append({
                "gene": gene, "era": era, "pmid": hit.get("pmid"), "pmcid": hit.get("pmcid"),
                "year": hit.get("pubYear"), "title": strip_tags(hit.get("title", "")),
                "open_access": hit.get("isOpenAccess") == "Y",
                "abstract": strip_tags(hit.get("abstractText", "")),
            })
        return out

    with ThreadPoolExecutor(5) as pool:
        flat = [h for batch in pool.map(one, jobs) for h in batch]

    merged: dict[str, dict[str, Any]] = {}
    for hit in flat:
        key = hit["pmid"] or hit["pmcid"] or hit["title"]
        if key in merged:
            merged[key]["genes"] = sorted(set(merged[key]["genes"]) | {hit["gene"]})
        else:
            merged[key] = {**hit, "genes": [hit["gene"]]}
            merged[key].pop("gene")
    return sorted(merged.values(), key=lambda h: (h["era"] != "2024_2026", -len(h["genes"]), h["title"]))


def passages(candidates: list[dict[str, Any]], brief: dict[str, Any]) -> list[dict[str, Any]]:
    genes = set(brief["mediating_ligands"] + brief["mediating_receptors"]
                + brief["downstream_prior_targets"] + brief["downstream_de_novo_targets"])
    pattern = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(sorted(map(re.escape, genes), key=len, reverse=True)) + r")(?![A-Za-z0-9])")
    chosen = [c for c in candidates if c["open_access"] and c["pmcid"]]
    chosen.sort(key=lambda c: (-len(c["genes"]), c["era"] != "2024_2026"))
    chosen = chosen[:MAX_FULLTEXT_PAPERS]

    full = paragraphs_many([c["pmcid"] for c in chosen])
    out = []
    for cand in chosen:
        paragraph_list = full.get(cand["pmcid"], [])
        picked: list[str] = []
        for paragraph in paragraph_list:
            for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z])", paragraph):
                if 60 <= len(sentence) <= 600 and pattern.search(sentence) and CELL_WORDS.search(sentence):
                    picked.append(sentence.strip())
                if len(picked) >= MAX_PASSAGES_PER_PAPER:
                    break
            if len(picked) >= MAX_PASSAGES_PER_PAPER:
                break
        if picked:
            out.append({"pmid": cand["pmid"], "pmcid": cand["pmcid"], "year": cand["year"],
                        "title": cand["title"], "era": cand["era"], "retrieval_depth": "full_text_xml",
                        "sentences": picked})
    return out


# --------------------------------------------------------------------------- digest
def write_digest(result: dict[str, Any], brief: dict[str, Any], path: Path) -> None:
    """A compact view of prefetch.json that a worker can read in one go."""
    label = profile(brief)["label"]
    out: list[str] = []
    add = out.append
    add(f"# Prefetch digest: {result['programme']}")
    add(f"Spec SHA-256 {result['spec_sha256'][:16]}. Niche {brief['niche_name']}; "
        f"{brief['sender_cell_type']} to {brief['receiver_cell_type']}; "
        f"ligands {', '.join(brief['mediating_ligands'])}; receptors {', '.join(brief['mediating_receptors'])}.")
    add("Open prefetch.json only for a record this digest points at.\n")

    add("## Curated edges (all PRIOR_RECOVERY: they restate the prior mask)")
    for e in result["omnipath_edges"]:
        sign = "+" if e["is_stimulation"] else ("-" if e["is_inhibition"] else "?")
        add(f"- OmniPath {e['source']} -> {e['target']} ({e['kind']}, sign {sign}, curation {e['curation_effort']}, "
            f"refs {', '.join(e['references'][:3])})")
    for e in result["signor_edges"][:40]:
        add(f"- SIGNOR {e['signor_id']} {e['source']} -> {e['target']}: {e['effect']}"
            f"{' [' + e['cell'] + ']' if e['cell'] else ''}, PMID {e['pmid']}")
    if len(result["signor_edges"]) > 40:
        add(f"- ... {len(result['signor_edges']) - 40} more SIGNOR edges in prefetch.json")

    add("\n## Tractability and clinical precedence (Open Targets)")
    for gene, info in result["opentargets"].items():
        if "error" in info:
            add(f"- {gene}: {info['error']}")
            continue
        names = f" ({info['approved_name']}; also {', '.join(info['aliases'][:5])})" if info.get("aliases") else ""
        t = info["tractability_true"]
        breast = [c for c in info["clinical_candidates"] if c["in_indication"]]
        add(f"- {gene}{names}: SM {','.join(t.get('SM', [])[:2]) or 'none'}; AB {','.join(t.get('AB', [])[:2]) or 'none'}; "
            f"{info['n_clinical_candidates']} clinical candidates, {len(breast)} in {label} "
            f"({', '.join(sorted({c['drug'] for c in breast if c['drug']})[:6])}); "
            f"safety: {', '.join(info['safety_liabilities'][:4]) or 'no liability records (absence of records, not clearance)'}")

    add(f"\n## Terminated, withdrawn or suspended {label} trials matched to a programme gene or its drugs")
    add("Many match a receptor through an established class of drug (for example HER2 therapy) and "
        "do not test this axis. Judge relevance; do not count them as evidence for or against by number.")
    by_match: dict[str, list[dict[str, Any]]] = {}
    for t in result["trials"]:
        by_match.setdefault(t["matched_on"].split(" (")[0], []).append(t)
    for key, items in sorted(by_match.items(), key=lambda kv: -len(kv[1])):
        add(f"### {key}: {len(items)} trials")
        for t in items[:10]:
            add(f"- {t['nct_id']} {t['status']}: {t['title'][:110]} | why: {t['why_stopped'][:140]}")
        if len(items) > 10:
            add(f"- ... {len(items) - 10} more in prefetch.json")

    add("\n## Primary-study candidates by era (title, PMID, open access)")
    for era in ERAS:
        rows = [h for h in result["literature"] if h["era"] == era]
        add(f"### {era}: {len(rows)} candidates")
        for h in rows[:25]:
            add(f"- PMID:{h['pmid']} {h['pmcid'] or ''} {'OA' if h['open_access'] else '--'} "
                f"[{','.join(h['genes'])}] {h['title'][:120]}")

    add("\n## Exact full-text sentences (copy a sentence verbatim to use it as a quote)")
    for p in result["passages"]:
        add(f"### {p['pmcid']} PMID:{p['pmid']} {p['year']} {p['title'][:100]}")
        for sentence in p["sentences"]:
            add(f"- {sentence}")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- main
def run_prefetch(fixture_path: Path, programme_dir: Path, omnipath_tsv: Path) -> dict[str, Any]:
    brief = json.loads((programme_dir / "research_brief.json").read_text(encoding="utf-8"))
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
    ensembl = {g["symbol"]: g["ensembl_id"]
               for p in fixture["gene_programmes"] for g in p["prior_masked_genes"] + p["de_novo_addon_genes"]}

    started = time.time()
    op = omnipath_edges(brief, omnipath_tsv)
    ot = opentargets(brief, ensembl)
    with ThreadPoolExecutor(3) as pool:
        f_signor = pool.submit(signor_edges, brief, op["uniprot"])
        f_trials = pool.submit(trials, brief, ot)
        f_lit = pool.submit(literature, brief, ot)
        sig, tri, lit = f_signor.result(), f_trials.result(), f_lit.result()
    pas = passages(lit, brief)

    result = {
        "programme": programme_dir.name,
        "spec_sha256": brief["spec_sha256"],
        "built_in_seconds": round(time.time() - started, 1),
        "omnipath_edges": op["edges"],
        "signor_edges": sig,
        "opentargets": ot,
        "trials": tri,
        "literature": lit,
        "passages": pas,
        "notes": [
            "Reactome REST, CPTAC/PDC and PaxDb are refused by the network policy; "
            "use the sci-bio-pathways skill for Reactome and report the proteomic sources as a gap.",
            "Trials come from one ClinicalTrials.gov v2 query per programme gene, restricted to "
            "TERMINATED, WITHDRAWN and SUSPENDED studies in the indication. Each record states "
            "whether the gene symbol, an Open Targets drug name, or only the registry intervention "
            "index matched it.",
        ],
    }
    (programme_dir / "prefetch.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    write_digest(result, brief, programme_dir / "prefetch_digest.md")
    return {
        "programme": programme_dir.name,
        "seconds": result["built_in_seconds"],
        "omnipath_edges": len(op["edges"]), "signor_edges": len(sig),
        "opentargets_genes": len(ot), "trials": len(tri),
        "literature_candidates": len(lit), "fulltext_papers_with_passages": len(pas),
    }


def main() -> None:
    print(json.dumps(run_prefetch(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))))


if __name__ == "__main__":
    main()
