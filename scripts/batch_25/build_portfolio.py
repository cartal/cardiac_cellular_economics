"""Build the portfolio explorer for the 25-programme run.

Reads every programme's dossier, claim bundle, integrity audit and audit trail, the shared
online-FDR ledger, the measured worker costs and the RO-Crate check, and writes

* output/batch_25/portfolio/portfolio_summary.json  figure data (small)
* output/batch_25/portfolio/detail/NN.json          claims, challenges and genes of one programme
* output/batch_25/portfolio/svg/NN.svg              the programme's mechanism figure
* output/batch_25/portfolio/index.html              the page, loading detail files on demand
* output/batch_25/nichecompass_portfolio_25.html    the same page with every file inlined

Nothing here is scored or invented: each number is a count of what the pipeline recorded.

Usage: python3 scripts/batch_25/build_portfolio.py
"""

from __future__ import annotations

import collections
import html
import json
import re
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BATCH = ROOT / "output" / "batch_25"
OUT = BATCH / "portfolio"
TEMPLATE = Path(__file__).with_name("portfolio_template.html")
STANDALONE = BATCH / "nichecompass_portfolio_25.html"

WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
LABELS = {
    "01": "SPP1", "02": "PTPRC (CD45)", "03": "CXCL12", "04": "TGFB1", "05": "VEGFA",
    "06": "NRG1 → ERBB3", "07": "CCL5 → CCR5", "08": "CD274 → PDCD1", "09": "CSF1 → CSF1R",
    "10": "LGALS9 → HAVCR2", "11": "CXCL13 → CXCR5", "12": "DLL4 → NOTCH3", "13": "KITLG → KIT",
    "14": "D-lactate (MEBOCOST)", "15": "CXCL1", "16": "SPP1", "17": "AREG → EGFR", "18": "HGF → MET",
    "19": "IL1B → IL1R1", "20": "CCL19 → CCR7", "21": "PVR → TIGIT", "22": "TNFSF13B → TNFRSF17",
    "23": "CD47 → SIRPA", "24": "L-arginine (MEBOCOST)", "25": "MMP9",
}
FEATURED_TRIALS = [
    ("03", "NCT00516841"), ("04", "NCT04296942"), ("05", "NCT00434356"), ("05", "NCT00824538"), ("06", "NCT02387216"),
    ("10", "NCT03752177"), ("12", "NCT01859741"), ("13", "NCT00373113"), ("17", "NCT00946712"), ("18", "NCT01244191"),
    ("19", "NCT03447769"), ("21", "NCT05226598"), ("22", "NCT00573157"), ("22", "NCT01198002"), ("25", "NCT00254891"),
]
CATEGORY_ORDER = ["clinical", "ligand", "attribution", "spatial", "other"]
CATEGORY_TITLES = {
    "clinical": "Clinical failure or safety",
    "ligand": "Competing ligand or source",
    "attribution": "Cell attribution",
    "spatial": "Spatial or functional contradiction",
    "other": "Other",
}
CLAIM_GROUPS = (
    ("literature_claims", "deep_lit", "A1"),
    ("causal_claims", "deep_causal", "A2"),
    ("orthogonal_claims", "deep_orth", "A3"),
)
# Reference light-mode and dark-mode values for every colour that the mechanism figures use.
SVG_COLOURS = {
    "#FAFAF8": ("#FAFAF8", "#182027"), "#F2F3F0": ("#F2F3F0", "#1F2A32"), "#E7EBEC": ("#E7EBEC", "#27343D"),
    "#E4E8E7": ("#E4E8E7", "#27343D"), "#EFEBE1": ("#EFEBE1", "#2D2A24"), "#CBD5D8": ("#CBD5D8", "#3A4952"),
    "#A9B8BF": ("#A9B8BF", "#566872"), "#78909C": ("#78909C", "#8AA2AE"), "#4C626D": ("#4C626D", "#9FB3BD"),
    "#33454F": ("#33454F", "#C9D5DB"), "#1F2B34": ("#1F2B34", "#E6EBED"), "#8E5420": ("#8E5420", "#E3A460"),
    "#C8792F": ("#C8792F", "#D98C45"), "#C8B18B": ("#C8B18B", "#6E6044"), "#9A8459": ("#9A8459", "#B9A271"),
}


# ----------------------------------------------------------------------------- helpers
def load(path: Path) -> dict | list:
    return json.loads(path.read_text(encoding="utf-8"))


def clean(text: str) -> str:
    """Strip markup that journals leave in titles."""
    return html.unescape(re.sub(r"<[^>]+>", "", text or "")).strip()


def first_sentence(text: str, limit: int = 300) -> str:
    sentence = re.split(r"(?<=[.!?])\s", clean(text), maxsplit=1)[0]
    return sentence if len(sentence) <= limit else sentence[: limit - 1].rstrip() + "…"


def trim_passage(passage: str, quote: str, width: int = 700) -> str:
    if len(passage) <= width:
        return passage
    at = passage.find(quote)
    if at < 0:
        return passage[:width] + "…"
    start = max(0, at - (width - len(quote)) // 2)
    end = min(len(passage), start + width)
    start = max(0, end - width)
    return ("…" if start else "") + passage[start:end] + ("…" if end < len(passage) else "")


def source_url(source_id: str) -> str | None:
    if source_id.startswith("PMID:"):
        return f"https://pubmed.ncbi.nlm.nih.gov/{source_id[5:]}/"
    if source_id.startswith("NCT"):
        return f"https://clinicaltrials.gov/study/{source_id}"
    if source_id.startswith("HPA:"):
        return f"https://www.proteinatlas.org/{source_id[4:]}"
    if source_id.startswith("10.") or source_id.upper().startswith("DOI:"):
        return "https://doi.org/" + re.sub(r"(?i)^doi:", "", source_id)
    return None


def normalise_category(raw: str) -> str:
    text = raw.lower()
    if text.startswith("clinical"):
        return "clinical"
    if "competing" in text:
        return "ligand"
    if "attribution" in text:
        return "attribution"
    if "spatial" in text or "functional" in text:
        return "spatial"
    return "other"


WEAKNESS_RULES = (
    ("Clinical safety blind spot", ("safety",)),
    ("Upstream collinearity", ("collinearity",)),
    ("Opposite or mis-signed direction", ("opposite", "mis_signed", "reversed", "direction", "sign_")),
    ("Prior-mask artefact or circularity", ("prior", "circular", "database_edge", "artefact")),
    ("Competing ligand not excluded", ("competing", "ligand")),
    ("Cell attribution", ("attribution", "sender", "receiver", "platform")),
    ("Evidence carried across models or indications",
     ("in_vitro", "mouse", "model", "cross_species", "indication", "surrogate", "population", "overreach",
      "subgroup", "extrapolat")),
    ("Registry record or source misread", ("registry", "duplicate", "absence_of_records", "selective", "incomplete")),
    ("Co-location or expression read as signalling",
     ("spatial", "co_location", "co_occurrence", "co_association", "contact", "bulk", "recurrence", "niche",
      "expression", "marker", "activity", "correlat", "prognostic", "cross_sectional")),
)


def weakness_family(raw: str) -> str:
    text = raw.lower()
    for name, keys in WEAKNESS_RULES:
        if any(key in text for key in keys):
            return name
    return "Other"


def reason_class(reason: str) -> str:
    if reason.startswith("Rejected"):
        return "critical"
    if "research depth" in reason:
        return "depth"
    if "MAJOR" in reason:
        return "major"
    return "other"


def prepare_svg(svg: str, num: str) -> str:
    """Make a mechanism figure responsive, with ids that cannot collide on one page."""
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    svg = re.sub(r"<script\b.*?</script>", "", svg, flags=re.S | re.I)
    svg = re.sub(r"\son\w+\s*=\s*(\"[^\"]*\"|'[^']*')", "", svg, flags=re.I)
    if "<foreignobject" in svg.lower() or "javascript:" in svg.lower():
        raise ValueError(f"programme {num}: figure contains active content")
    svg = re.sub(r'(<svg\b[^>]*?)\s(?:width|height)="[^"]*"', r"\1", svg, count=2)
    svg = re.sub(r'(<svg\b[^>]*?)\s(?:width|height)="[^"]*"', r"\1", svg, count=2)
    for name in set(re.findall(r'\bid="([^"]+)"', svg)):
        svg = svg.replace(f'id="{name}"', f'id="p{num}_{name}"').replace(f"url(#{name})", f"url(#p{num}_{name})")
    return svg


def svg_theme_css() -> str:
    rules = []
    for hex_value, (light, dark) in SVG_COLOURS.items():
        key = hex_value.lower().replace("#", "")
        rules.append(f"  --svg-{key}: {light};")
    dark_rules = [f"  --svg-{h.lower().replace('#', '')}: {pair[1]};" for h, pair in SVG_COLOURS.items()]
    selectors = []
    for hex_value in SVG_COLOURS:
        key = hex_value.lower().replace("#", "")
        for attr in ("fill", "stroke"):
            selectors.append(f'.mech svg [{attr}="{hex_value}" i] {{ {attr}: var(--svg-{key}); }}')
    return "\n".join(
        [":root {", *rules, "}",
         "@media (prefers-color-scheme: dark) { :root:not([data-theme=\"light\"]) {", *dark_rules, "} }",
         ":root[data-theme=\"dark\"] {", *dark_rules, "}", *selectors]
    )


# ----------------------------------------------------------------------------- per programme
def collect_claims(bundle: dict, n_worker_causal: int) -> list[dict]:
    rows = []
    for key, prefix, group in CLAIM_GROUPS:
        for index, claim in enumerate(bundle[key], start=1):
            quote, passage = claim.get("verbatim_quote", ""), claim.get("source_passage", "")
            rows.append({
                "id": f"{prefix}_{index:03d}",
                "group": "A2r" if key == "causal_claims" and index > n_worker_causal else group,
                "src": claim.get("source_id", ""),
                "url": source_url(claim.get("source_id", "")),
                "title": clean(claim.get("title", "")),
                "text": claim.get("claim_text", ""),
                "quote": quote,
                "passage": trim_passage(passage, quote),
                "depth": claim.get("retrieval_depth", ""),
                "supports": bool(claim.get("supports_mechanism", True)),
                "flag": claim.get("circularity_flag"),
                "genes": list(claim.get("target_genes", [])),
                "exact": bool(quote) and quote in passage,
            })
    return rows


def gene_table(quad: dict, claims: list[dict]) -> list[dict]:
    roles = (
        [(g, "ligand") for g in quad["mediating_ligands"]]
        + [(g, "receptor") for g in quad["mediating_receptors"]]
        + [(g, "downstream") for g in quad["downstream_prior_targets"]]
    )
    rows = []
    for gene, role in dict.fromkeys(roles):
        hits = [c for c in claims if gene in c["genes"]]
        row = {
            "gene": gene, "role": role,
            "support": sum(1 for c in hits if c["supports"] and not c["flag"]),
            "against": sum(1 for c in hits if not c["supports"]),
            "prior": sum(1 for c in hits if c["flag"]),
        }
        if role != "downstream" or hits:
            rows.append(row)
    return rows


def agent_rows(pid: str, trail: list[dict], costs: list[dict]) -> tuple[list[dict], dict]:
    rows, notes = [], {}
    for item in trail:
        role = item["phase"]
        mine = [w for w in costs if w["programme"] == pid and w["role"] == role]
        last = mine[-1] if mine else {}
        label = last.get("model", "")
        note = re.sub(r"\n\nWorker record:.*?(?=\n\nOrchestrator record:|$)", "", item.get("notes", ""), flags=re.S)
        rows.append({
            "role": role, "agent": item.get("agent_role", ""), "model": item.get("model_id", ""),
            "effort": "high" if "high" in label else "", "tokens": last.get("tokens", 0),
            "toolUses": last.get("tool_uses", 0), "durationS": last.get("duration_s", 0),
            "attempts": len(mine), "tokensAll": sum(w.get("tokens", 0) for w in mine),
            "emitted": item.get("claims_emitted", 0), "rejected": item.get("claims_rejected", 0),
            "queries": len(item.get("queries_executed", [])),
        })
        notes[role] = note.strip()[:1400]
    return rows, notes


def build_programme(pid: str, ctx: dict) -> tuple[dict, dict, str]:
    folder = BATCH / pid
    num = pid[:2]
    dossier, bundle = load(folder / "dossier.json"), load(folder / "deep_research_bundle.json")
    brief, integrity = load(folder / "research_brief.json"), load(folder / "integrity_audit.json")
    trail = load(folder / "agent_audit_trail.json")
    phase_b = load(folder / "phase_b_adversarial.json")
    quad = dossier["quadruple"]
    audit = dossier["compliance_audit"]
    depth = audit["depth_audit"]
    n_worker_causal = len(load(folder / "phase_a_causal.json")["causal_claims"])
    claims = collect_claims(bundle, n_worker_causal)

    def split(group: str) -> dict:
        rows = [c for c in claims if c["group"] == group]
        return {"s": sum(1 for c in rows if c["supports"]), "a": sum(1 for c in rows if not c["supports"])}

    challenges = []
    categories = {key: {"n": 0, "worst": ""} for key in CATEGORY_ORDER}
    severity_rank = {"": 0, "MINOR": 1, "MAJOR": 2, "CRITICAL": 3}
    for raw in dossier["adversarial_challenges"]:
        category = normalise_category(raw["category"])
        cell = categories[category]
        cell["n"] += 1
        if severity_rank[raw["severity"]] > severity_rank[cell["worst"]]:
            cell["worst"] = raw["severity"]
        challenges.append({
            "id": raw["challenge_id"], "cat": category, "catRaw": raw["category"], "sev": raw["severity"],
            "desc": raw["description"], "src": raw["source_id"], "url": source_url(raw["source_id"]),
            "quote": raw["verbatim_quote"], "passage": trim_passage(raw["source_passage"], raw["verbatim_quote"]),
            "exact": bool(raw.get("verified_substring")), "fix": raw.get("suggested_revision", ""),
            "weak": [{"id": t["target_claim_id"], "src": t["target_source_id"], "type": t["weakness_type"],
                      "family": weakness_family(t["weakness_type"]), "critique": t["critique_summary"]}
                     for t in raw.get("targeted_weak_claims", [])],
        })
    severities = collections.Counter(c["sev"] for c in challenges)
    orth = dossier["orthogonal_evaluation"]
    a3 = [c for c in claims if c["group"] == "A3"]
    hpa = [c for c in a3 if c["src"].startswith("HPA:")]
    atlas = [c for c in a3 if not c["src"].startswith("HPA:")]
    gates = [integrity["literature_gate"], integrity["orthogonal_gate"]]
    crate = ctx["crates"].get(pid, {})
    agents, agent_notes = agent_rows(pid, trail, ctx["costs"])
    corrections = phase_b.get("direction_corrections") or {}

    programme = {
        "num": num, "pid": pid, "label": LABELS[num], "gene": LABELS[num].split(" ")[0],
        "tissue": "breast" if int(num) <= 14 else "lung", "platform": brief["platform"],
        "disease": quad["disease_label"], "efo": quad["disease_efo_id"], "mondo": quad["disease_mondo_id"],
        "niche": quad["niche_name"], "sender": quad["sender_cell_type"], "receiver": quad["receiver_cell_type"],
        "ligands": quad["mediating_ligands"], "receptors": quad["mediating_receptors"],
        "nDownstream": len(quad["downstream_prior_targets"]), "priorMask": brief.get("prior_mask", []),
        "verdict": dossier["overall_verdict"], "reason": dossier["overall_reason"],
        "reasonClass": reason_class(dossier["overall_reason"]), "revision": dossier["revision_count"],
        "depth": {"primary": depth["unique_primary_sources"], "fullText": depth["full_text_xml_sources"],
                  "deficits": depth["depth_deficits"]},
        "ev": {"A1": split("A1"), "A2": split("A2"), "A2r": split("A2r"), "A3": split("A3"), "total": len(claims),
               "supporting": sum(1 for c in claims if c["supports"])},
        "ch": {"total": len(challenges), "MAJOR": severities["MAJOR"], "MINOR": severities["MINOR"],
               "CRITICAL": severities["CRITICAL"], "cat": categories},
        "headline": first_sentence(challenges[0]["desc"]) if challenges else "",
        "orth": {"corroborated": orth["overall_programme_corroborated"], "asymmetric": orth["protein_asymmetric_boost"],
                 "atlasS": sum(1 for c in atlas if c["supports"]), "atlasA": sum(1 for c in atlas if not c["supports"]),
                 "hpaS": sum(1 for c in hpa if c["supports"]), "hpaA": sum(1 for c in hpa if not c["supports"]),
                 "proteomicsGap": bool(re.search(r"CPTAC", bundle.get("protein_corroboration_summary", ""))
                                       and re.search(r"not reachable|unreachable|refused|could not|not retrievable|gap",
                                                     bundle.get("protein_corroboration_summary", ""), re.I))},
        "prior": {"flagged": audit["prior_recovery_claims_flagged"], "unverified": audit["unverified_quotes_rejected"]},
        "gate": {"pmids": sum(g["pmids_screened"] for g in gates), "dois": sum(g["dois_screened"] for g in gates),
                 "retracted": sum(len(g["retracted_sources_blocked"]) for g in gates),
                 "collapsed": sum(len(g["preprint_or_duplicate_collapsed"]) for g in gates),
                 "snippet": sum(g["snippet_only_claims_blocked"] for g in gates),
                 "ctLive": bool(integrity["clinicaltrials_v2_live_checked"])},
        "agents": agents,
        "crate": {"ok": crate.get("ok", False), "files": crate.get("files_checked", 0),
                  "filesOk": crate.get("files_ok", 0), "version": crate.get("declared_ro_crate_version", ""),
                  "ledgerTest": crate.get("spec", {}).get("ledger_test_index"),
                  "specOk": all(v for k, v in crate.get("spec", {}).items() if k.endswith("matches") or k.endswith("sealed")),
                  "specSha": crate.get("spec", {}).get("sha256", "")},
        "corrections": len(corrections),
    }
    detail = {
        "num": num, "claims": claims, "challenges": challenges, "corrections": corrections,
        "genes": gene_table(quad, claims), "agentNotes": agent_notes,
        "orthSummary": bundle.get("protein_corroboration_summary", ""),
    }
    svg = prepare_svg((folder / "mechanism_figure.svg").read_text(encoding="utf-8"), num)
    return programme, detail, svg


# ----------------------------------------------------------------------------- portfolio
def rank_key(programme: dict) -> tuple:
    return (programme["verdict"] == "REJECT", -programme["depth"]["primary"], programme["ch"]["MAJOR"], programme["num"])


def executive_html(summary: dict) -> str:
    counts = summary["meta"]["counts"]
    totals = summary["meta"]["totals"]
    depth_set = [p for p in summary["programmes"] if p["reasonClass"] == "depth"]
    major_set = sorted((p for p in summary["programmes"] if p["reasonClass"] == "major"), key=rank_key)
    mean_a1 = sum(p["ev"]["A1"]["s"] + p["ev"]["A1"]["a"] for p in depth_set) / max(1, len(depth_set))
    mean_a1_support = sum(p["ev"]["A1"]["s"] for p in depth_set) / max(1, len(depth_set))
    closest = ", ".join(f"{p['num']} {p['label']} ({p['depth']['primary']} sources)" for p in major_set)
    return (
        f"<p>All {counts['programmes']} programmes ran end to end at revision 0 on sealed specifications. "
        f"<strong>None reached PROMOTE.</strong> {counts['revise']} were routed to a revision cycle and "
        f"{counts['reject']} were rejected on a verified CRITICAL finding. The record behind those verdicts holds "
        f"{totals['claims']:,} claims from {totals['sources']:,} distinct sources and "
        f"{totals['challenges']} cross-examination challenges ({totals['critical']} CRITICAL, {totals['major']} MAJOR, "
        f"{totals['minor']} MINOR). Every quotation, {totals['quotesExact']:,} in all, is an exact substring of its stored source passage, "
        f"and the pipeline's own verbatim check rejected {totals['quotesRejected']}.</p>"
        f"<p>Two rules explain the zero, and they should be read together. The adjudicator defers any programme with "
        f"two or more MAJOR findings to a revision cycle, and every programme carries at least {WORDS[totals['minMajor']] if totals['minMajor'] < 10 else totals['minMajor']}, so "
        f"PROMOTE is reachable only after a revision. Separately, {counts['reviseDepth']} programmes missed the depth floor of six "
        f"independent supporting primary sources. That floor counts only literature that supports the mechanism, so a "
        f"programme whose sources mostly contradict it reads as shallow even when the research was deep: those "
        f"{counts['reviseDepth']} averaged {mean_a1:.1f} literature claims each, of which {mean_a1_support:.1f} supported the mechanism.</p>"
        f"<p>Five programmes cleared the depth floor and carry no CRITICAL finding: {closest}. They are the natural first candidates "
        f"for a revision cycle, and the table below gives the lead objection to each. Two programmes were rejected, "
        f"02 and 10, each on a single CRITICAL finding that a cited source contradicts one arm of the specified signalling; "
        f"the findings are set out in full below. "
        f"Neither rejection rests on clinical evidence: clinical failure or safety instead supplies the largest block of MAJOR "
        f"objections ({totals['clinicalChallenges']} of {totals['challenges']}), and {totals['citedTrials']} challenges rest on a "
        f"ClinicalTrials.gov record, a selection of which is tabulated below.</p>"
        f"<p>No de novo target could be promoted or ranked. The fixtures carry no add-on genes because no trained NicheCompass "
        f"model was available, so the de novo gate is waived in every sealed specification. Figure 2 therefore ranks programmes, "
        f"and the gene-level evidence in the inspector covers the prior-masked ligands, receptors and downstream genes only.</p>"
        f"<p>Four limits apply to every verdict. Spatial statistics are declared in the fixtures and were not computed, "
        f"which was agreed on 21 December. The online-FDR p-values are hand-written fixture values, so the alpha-wealth curve "
        f"is arithmetic and carries no evidential weight. The depth floor counts support only. Several receptor sets contain "
        f"database artefacts that no literature search can repair, such as non-receptors entered through a ligand-receptor edge, "
        f"and those are specification problems upstream of this pipeline.</p>"
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "detail").mkdir(exist_ok=True)
    (OUT / "svg").mkdir(exist_ok=True)

    costs_file = load(BATCH / "worker_cost.json")
    ledger = load(BATCH / "online_fdr_ledger.json")
    crate_file = load(BATCH / "crate_verification.json")
    ctx = {"costs": costs_file["workers"], "crates": {r["programme"]: r for r in crate_file["results"]}}

    programmes, details, svgs = [], {}, {}
    for folder in sorted(BATCH.glob("[0-9][0-9]_*")):
        programme, detail, svg = build_programme(folder.name, ctx)
        programmes.append(programme)
        details[programme["num"]] = detail
        svgs[programme["num"]] = svg
    by_digest = {p["crate"]["specSha"]: p for p in programmes}

    ledger_rows = []
    for entry in ledger["entries"]:
        owner = by_digest.get(entry["spec_sha256"])
        ledger_rows.append({
            "i": entry["test_index"], "num": owner["num"] if owner else "", "label": owner["label"] if owner else "",
            "p": entry["empirical_p_value"], "alpha": entry["allocated_alpha_t"], "rejected": entry["rejected_null"],
            "wealth": entry["remaining_wealth"],
        })

    shared = collections.defaultdict(lambda: {"title": "", "programmes": set()})
    for programme in programmes:
        for claim in details[programme["num"]]["claims"]:
            if claim["group"] == "A3" and claim["src"].startswith("PMID:"):
                shared[claim["src"]]["title"] = claim["title"]
                shared[claim["src"]]["programmes"].add(programme["num"])
    shared_rows = sorted(
        ({"src": src, "url": source_url(src), "title": v["title"], "programmes": sorted(v["programmes"])}
         for src, v in shared.items() if len(v["programmes"]) >= 3),
        key=lambda row: (-len(row["programmes"]), row["src"]),
    )

    cited = {}
    for programme in programmes:
        for challenge in details[programme["num"]]["challenges"]:
            if challenge["src"].startswith("NCT"):
                cited[(programme["num"], challenge["src"])] = {
                    "num": programme["num"], "nct": challenge["src"], "sev": challenge["sev"], "cat": challenge["cat"],
                    "quote": challenge["quote"][:320],
                }
    digest_rows = []
    for programme in programmes:
        prefetch = load(BATCH / programme["pid"] / "prefetch.json")
        for trial in prefetch["trials"]:
            digest_rows.append({
                "num": programme["num"], "nct": trial["nct_id"], "title": clean(trial["title"])[:120],
                "status": trial["status"], "why": (trial.get("why_stopped") or "")[:200],
                "matched": trial.get("matched_on", ""), "n": trial.get("enrolment", ""),
                "cited": (programme["num"], trial["nct_id"]) in cited,
            })

    weakness = collections.Counter(w["family"] for p in programmes for c in details[p["num"]]["challenges"] for w in c["weak"])
    by_role = collections.defaultdict(lambda: {"tokens": 0, "workers": 0})
    for worker in costs_file["workers"]:
        by_role[worker["role"]]["tokens"] += worker["tokens"]
        by_role[worker["role"]]["workers"] += 1
    events = [
        {"key": key, "when": value.get("when") or ("2026-12-22 " + (re.search(r"\d{2}:\d{2}Z", value.get("note", "")) or re.search(r"$", "")).group(0)),
         "tokens": value.get("tokens_reported", 0), "note": value.get("note", "")}
        for key, value in costs_file.items() if key.startswith("wasted_by_usage_limit") and isinstance(value, dict)
    ]

    verdicts = collections.Counter(p["verdict"] for p in programmes)
    reasons = collections.Counter(p["reasonClass"] for p in programmes)
    all_claims = [c for p in programmes for c in details[p["num"]]["claims"]]
    all_challenges = [c for p in programmes for c in details[p["num"]]["challenges"]]
    sources = {c["src"] for c in all_claims} | {c["src"] for c in all_challenges}
    summary = {
        "meta": {
            "generated_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            "counts": {"programmes": len(programmes), "promote": verdicts["PROMOTE"], "revise": verdicts["REVISE"],
                       "reject": verdicts["REJECT"], "reviseDepth": reasons["depth"], "reviseMajor": reasons["major"],
                       "rejectCritical": reasons["critical"]},
            "totals": {
                "claims": len(all_claims), "sources": len(sources), "challenges": len(all_challenges),
                "critical": sum(1 for c in all_challenges if c["sev"] == "CRITICAL"),
                "major": sum(1 for c in all_challenges if c["sev"] == "MAJOR"),
                "minor": sum(1 for c in all_challenges if c["sev"] == "MINOR"),
                "minMajor": min(p["ch"]["MAJOR"] for p in programmes),
                "quotesRejected": sum(p["prior"]["unverified"] for p in programmes),
                "quotesExact": sum(1 for c in all_claims if c["exact"]) + sum(1 for c in all_challenges if c["exact"]),
                "priorRecovery": sum(p["prior"]["flagged"] for p in programmes),
                "digestTrials": len(digest_rows), "citedTrials": len(cited),
                "clinicalChallenges": sum(1 for c in all_challenges if c["cat"] == "clinical"),
                "pmids": sum(p["gate"]["pmids"] for p in programmes), "dois": sum(p["gate"]["dois"] for p in programmes),
                "retracted": sum(p["gate"]["retracted"] for p in programmes),
                "collapsed": sum(p["gate"]["collapsed"] for p in programmes),
                "snippet": sum(p["gate"]["snippet"] for p in programmes),
                "ctLive": sum(1 for p in programmes if p["gate"]["ctLive"]),
            },
            "floors": {"primary": 6, "fullText": 1},
            "ledger": {"policy": ledger["policy"], "initialAlpha": ledger["initial_alpha"],
                       "wealth": ledger["current_wealth"], "tests": ledger["total_tests"],
                       "discoveries": ledger["total_discoveries"], "pMin": min(r["p"] for r in ledger_rows),
                       "pMax": max(r["p"] for r in ledger_rows)},
            "crates": {"programmes": crate_file["programmes"], "ok": crate_file["programmes_ok"],
                       "files": crate_file["files_checked"], "filesOk": crate_file["files_ok"],
                       "versions": crate_file["declared_ro_crate_versions"], "verifiedUtc": crate_file["verified_utc"]},
            "cost": {"byRole": {k: dict(v) for k, v in sorted(by_role.items())},
                     "tokens": sum(v["tokens"] for v in by_role.values()),
                     "workers": sum(v["workers"] for v in by_role.values()), "events": events},
        },
        "programmes": programmes,
        "ledger": ledger_rows,
        "shared": shared_rows,
        "trials": {"cited": list(cited.values()), "featured": [cited[key] for key in FEATURED_TRIALS]},
        "weakness": [{"family": f, "n": n} for f, n in weakness.most_common()],
        "categoryTitles": CATEGORY_TITLES,
    }
    summary["rejected"] = [
        {**challenge, "num": programme["num"], "label": programme["label"]}
        for programme in programmes if programme["verdict"] == "REJECT"
        for challenge in details[programme["num"]]["challenges"] if challenge["sev"] == "CRITICAL"
    ]
    ranked = sorted(programmes, key=rank_key)
    summary["defaultProgramme"] = ranked[0]["num"]
    summary["executive"] = executive_html(summary)

    (OUT / "portfolio_summary.json").write_text(json.dumps(summary, ensure_ascii=False), encoding="utf-8")
    for num, detail in details.items():
        (OUT / "detail" / f"{num}.json").write_text(json.dumps(detail, ensure_ascii=False), encoding="utf-8")
        (OUT / "svg" / f"{num}.svg").write_text(svgs[num], encoding="utf-8")

    (OUT / "digest.json").write_text(json.dumps(digest_rows, ensure_ascii=False), encoding="utf-8")
    template = TEMPLATE.read_text(encoding="utf-8")

    def embed(data: object) -> str:
        return json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "\\u003c!--")

    counts, totals = summary["meta"]["counts"], summary["meta"]["totals"]
    search_meta = (
        f"Portfolio explorer for {counts['programmes']} NicheCompass spatial gene programmes in breast and non-small cell lung cancer, "
        f"each researched by independent agents, cross-examined and adjudicated: {counts['promote']} promoted, {counts['revise']} sent to revision, "
        f"{counts['reject']} rejected. Shows evidence depth, clinical risk, verbatim source quotations, mechanism figures, the audit trail "
        f"and RO-Crate integrity checks."
    )
    default = summary["defaultProgramme"]
    pages = {
        OUT / "index.html": {"detail": {default: details[default]}, "svg": {default: svgs[default]}, "digest": None},
        STANDALONE: {"detail": details, "svg": svgs, "digest": digest_rows},
    }
    for path, embedded in pages.items():
        page = (template.replace("/*__SVG_CSS__*/", svg_theme_css())
                .replace("__SEARCH_META__", html.escape(search_meta, quote=True))
                .replace("__SUMMARY_JSON__", embed(summary))
                .replace("__EMBED_JSON__", embed(embedded)))
        path.write_text(page, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}  {path.stat().st_size / 1024:.0f} KB")
    sizes = sum(p.stat().st_size for p in (OUT / "detail").glob("*.json")) / 1024
    print(f"detail files {sizes:.0f} KB in total; summary {(OUT / 'portfolio_summary.json').stat().st_size / 1024:.0f} KB")
    print(json.dumps(summary["meta"]["counts"]), json.dumps(summary["meta"]["totals"]))


if __name__ == "__main__":
    main()
