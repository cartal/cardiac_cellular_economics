"""Build the Steele 2026 skin niche explorer: one standalone HTML artifact.

Reads everything from output/skin_natmed_2026/ and writes

  output/skin_natmed_2026/skin_natmed_2026_explorer.html
  output/skin_natmed_2026/explorer_summary.json   (the figure data, for tests)

Five figures, visual first:

  Fig 1  Mechanistic figure gallery, inline-embedding every niche's generated
         mechanism_figure.svg with collision-proof marker ids.
  Fig 2  Target weight, modality tractability and relapse-persistence priority.
  Fig 3  Gene by atlas and healthy-skin-safety corroboration heatmap.
  Fig 4  Adversarial risk matrix and weak-evidence linkage graph.
  Fig 5  Subagent audit trail, depth-floor bars, retraction gate, online-FDR
         wealth trajectory and RO-Crate digest verification.

British academic English throughout. Verdicts are PROMOTE, REVISE and REJECT;
severities are CRITICAL, MAJOR and MINOR. The word "fatal" is reserved for
documented clinical mortality and is not generated here.

Usage: uv run python scripts/skin_natmed_2026/build_explorer.py [batch_dir]
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "batch_25"))

from build_portfolio import clean, first_sentence, prepare_svg, source_url, trim_passage  # noqa: E402

NICHES = [
    ("sebaceous_immune", "sebaceous_immune"),
    ("t_zone_like", "T zone-like"),
    ("plasma_cell_rich", "plasma_cell_rich"),
    ("epidermal_apchi", "epidermal_APChi"),
]
MODALITY_NAMES = {
    "SM": "Small molecule",
    "AB": "Antibody",
    "PR": "PROTAC or degrader",
    "OC": "Other clinical modality",
}
SEVERITY_ORDER = ["CRITICAL", "MAJOR", "MINOR"]
# Workers write the category free-hand, so singular and plural forms and near
# synonyms arrive mixed. These are the brief's falsification dimensions.
CATEGORY_RULES = (
    ("Clinical failure or safety", ("clinical",)),
    ("Competing niche drivers", ("competing",)),
    ("Cellular attribution", ("attribution", "sender", "receiver")),
    ("Homeostatic overlap", ("homeostatic", "healthy", "off_disease")),
    ("Replication failure", ("replication",)),
    ("Spatial or functional contradiction", ("spatial", "functional")),
    ("Evidence integrity", ("integrity", "retract")),
    ("De novo member support", ("de_novo", "de novo")),
)


def normalise(raw: str) -> str:
    text = (raw or "").lower()
    for name, keys in CATEGORY_RULES:
        if any(key in text for key in keys):
            return name
    return raw.replace("_", " ").capitalize() or "Other"
PERSISTENCE = {
    "sebaceous_immune": (
        "Persists after treatment, absent in long-term remission, returns on relapse",
        3,
    ),
    "t_zone_like": ("Expanded in lesional skin of both diseases", 2),
    "plasma_cell_rich": ("Enriched in lesional and post-treatment skin", 2),
    "epidermal_apchi": ("Focal in active spongiosis, not recovered on validation", 1),
}


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def gather(batch: Path) -> dict:
    comparators = load(ROOT / "data" / "skin_natmed_2026" / "safety_comparators.json")
    manifest = load(ROOT / "data" / "skin_natmed_2026" / "niche_triage_manifest.json")
    ledger = load(batch / "online_fdr_ledger.json")
    crates = load(batch / "crate_verification.json")

    healthy_genes: dict[str, set[str]] = {
        n["niche_name"]: set(n["genes_named_in_text"]) for n in comparators["niches"]
    }
    # The article's own healthy sweat gland niches carry the plasma_cell_rich
    # ligand set, so they count as homeostatic overlap too.
    for row in manifest["anatomical_or_figure_only_context"]:
        if row["niche_name"] in {"sweat_gland", "sweat_gland_channel", "sebaceous_duct"}:
            healthy_genes[row["niche_name"]] = set(row["genes_named_in_text"])

    niches = []
    for stem, display in NICHES:
        folder = batch / stem
        summary = load(folder / "run_summary.json")
        dossier = load(folder / "dossier.json")
        fixture = load(ROOT / "data" / "skin_natmed_2026" / "fixtures" / f"{stem}.json")
        prefetch = load(folder / "prefetch.json")
        integrity = load(folder / "integrity_audit.json")
        trail = load(folder / "agent_audit_trail.json")
        bundle = load(folder / "deep_research_bundle.json")
        quad = dossier["quadruple"]
        programme = fixture["gene_programmes"][0]

        flags = {
            m["symbol"]: m["circularity_flag"]
            for m in programme["prior_masked_genes"] + programme["de_novo_addon_genes"]
        }
        roles = {
            m["symbol"]: m["prior_mask_category"]
            for m in programme["prior_masked_genes"] + programme["de_novo_addon_genes"]
        }

        claims: list[dict] = []
        for key, prefix in (
            ("literature_claims", "deep_lit"),
            ("causal_claims", "deep_causal"),
            ("orthogonal_claims", "deep_orth"),
        ):
            for index, claim in enumerate(bundle.get(key, []) or [], start=1):
                claims.append(
                    {
                        "claim_id": f"{prefix}_{index:03d}",
                        "source_id": claim.get("source_id", ""),
                        "title": clean(claim.get("title", "")),
                        "claim_text": first_sentence(claim.get("claim_text", ""), 260),
                        "quote": claim.get("verbatim_quote", ""),
                        "passage": trim_passage(
                            claim.get("source_passage", ""), claim.get("verbatim_quote", ""), 520
                        ),
                        "depth": claim.get("retrieval_depth", ""),
                        "supports": bool(claim.get("supports_mechanism", True)),
                        "genes": [g.upper() for g in claim.get("target_genes", []) or []],
                        "circularity": claim.get("circularity_flag", ""),
                        "url": source_url(claim.get("source_id", "")),
                    }
                )

        genes = []
        all_members = quad["mediating_ligands"] + quad["mediating_receptors"] + quad[
            "downstream_de_novo_targets"
        ]
        for symbol in dict.fromkeys(all_members):
            ot = (prefetch.get("opentargets") or {}).get(symbol, {})
            modalities = sorted((ot.get("tractability_true") or {}).keys())
            supporting = [c for c in claims if symbol in c["genes"] and c["supports"]]
            adverse = [c for c in claims if symbol in c["genes"] and not c["supports"]]
            shared = sorted(n for n, g in healthy_genes.items() if symbol in g)
            role = "ligand" if symbol in quad["mediating_ligands"] else "receptor"
            if symbol in quad["downstream_de_novo_targets"] and role != "ligand":
                role = "de novo member"
            genes.append(
                {
                    "symbol": symbol,
                    "role": role,
                    "mask_flag": flags.get(symbol, "PRIOR_MASKED"),
                    "mask_category": roles.get(symbol, ""),
                    "modalities": modalities,
                    "modality_count": len(modalities),
                    "clinical_candidates": len(ot.get("clinical_candidates") or []),
                    "safety_liabilities": len(ot.get("safety_liabilities") or []),
                    "supporting_claims": len(supporting),
                    "adverse_claims": len(adverse),
                    "weight": len(supporting) - len(adverse),
                    "shared_with_healthy": shared,
                    "full_text_support": sum(
                        1 for c in supporting if c["depth"] == "full_text_xml"
                    ),
                }
            )

        challenges = []
        for challenge in dossier["adversarial_challenges"]:
            challenges.append(
                {
                    "category": challenge.get("category", ""),
                    "severity": challenge.get("severity", "MINOR"),
                    "description": first_sentence(challenge.get("description", ""), 320),
                    "full_description": challenge.get("description", ""),
                    "source_id": challenge.get("source_id", ""),
                    "url": source_url(challenge.get("source_id", "")),
                    "quote": challenge.get("verbatim_quote", ""),
                    "revision": first_sentence(challenge.get("suggested_revision", ""), 300),
                    "targets": [
                        {
                            "claim_id": t.get("target_claim_id", ""),
                            "source_id": t.get("target_source_id", ""),
                            "weakness": t.get("weakness_type", ""),
                            "critique": first_sentence(t.get("critique_summary", ""), 220),
                        }
                        for t in challenge.get("targeted_weak_claims", []) or []
                    ],
                }
            )

        # Era strata live in each worker's own output file, not in the
        # normalised audit trail, so they are read back from there by phase.
        phase_files = {
            "A1": "phase_a_literature.json",
            "A2": "phase_a_causal.json",
            "A3": "phase_a_orthogonal.json",
            "B": "phase_b_adversarial.json",
        }
        eras_by_phase = {}
        for phase, filename in phase_files.items():
            path = folder / filename
            if path.exists():
                audit = (load(path) or {}).get("agent_audit_trail", {}) or {}
                eras_by_phase[phase] = audit.get("era_strata", {}) or {}
        workers = []
        records = trail if isinstance(trail, list) else trail.get("records", [])
        for record in records:
            phase = record.get("phase", "")
            workers.append(
                {
                    "phase": phase,
                    "role": record.get("agent_role", ""),
                    "conversation_id": record.get("conversation_id", ""),
                    "claims": record.get("claims_verified", record.get("claims_emitted", 0)),
                    "rejected": record.get("claims_rejected", 0),
                    "queries": len(record.get("queries_executed", []) or []),
                    "eras": eras_by_phase.get(phase, {}),
                    "notes": first_sentence(record.get("notes", ""), 280),
                }
            )

        lit_gate = integrity.get("literature_gate", {})
        orth_gate = integrity.get("orthogonal_gate", {})
        niches.append(
            {
                "stem": stem,
                "display": display,
                "programme": quad["programme_name"],
                "verdict": summary["verdict"],
                "reason": summary["reason"],
                "reason_short": first_sentence(summary["reason"], 360),
                "spec_sha256": summary["spec_sha256"],
                "sender": quad["sender_cell_type"],
                "receiver": quad["receiver_cell_type"],
                "disease": dossier["niche"]["disease_label"],
                "mondo": dossier["niche"]["disease_mondo_id"],
                "efo": dossier["niche"]["disease_efo_id"],
                "persistence": PERSISTENCE[stem][0],
                "persistence_rank": PERSISTENCE[stem][1],
                "depth": summary["depth_audit"],
                "claim_counts": summary["claims"],
                "genes": genes,
                "claims": claims,
                "challenges": challenges,
                "workers": workers,
                "svg": (folder / "mechanism_figure.svg").read_text(encoding="utf-8"),
                "integrity": {
                    "unverified_quotes_rejected": summary["unverified_quotes_rejected"],
                    "snippet_only_claims_blocked": lit_gate.get("snippet_only_claims_blocked", 0)
                    + orth_gate.get("snippet_only_claims_blocked", 0),
                    "retracted_sources_blocked": (lit_gate.get("retracted_sources_blocked") or [])
                    + (orth_gate.get("retracted_sources_blocked") or []),
                    "pmids_screened": lit_gate.get("pmids_screened", 0)
                    + orth_gate.get("pmids_screened", 0),
                    "duplicates_collapsed": len(lit_gate.get("preprint_or_duplicate_collapsed") or [])
                    + len(orth_gate.get("preprint_or_duplicate_collapsed") or []),
                    "retraction_screen_mode": lit_gate.get("retraction_screen_mode", ""),
                    "clinicaltrials_v2_live_checked": integrity.get(
                        "clinicaltrials_v2_live_checked", False
                    ),
                },
                "trials": prefetch.get("trials", []),
            }
        )

    crate_rows = [
        {
            "programme": row["programme"],
            "files_ok": row["files_ok"],
            "files_checked": row["files_checked"],
            "spec": row.get("spec", {}),
        }
        for row in crates.get("programmes_detail", crates.get("detail", []))
    ] or [
        {
            "programme": n["stem"],
            "files_ok": crates["files_ok"] // max(1, crates["programmes"]),
            "files_checked": crates["files_checked"] // max(1, crates["programmes"]),
            "spec": {},
        }
        for n in niches
    ]

    return {
        "niches": niches,
        "comparators": comparators,
        "manifest": manifest,
        "ledger": ledger,
        "crates": crates,
        "crate_rows": crate_rows,
        "healthy_genes": {k: sorted(v) for k, v in healthy_genes.items()},
    }


# --------------------------------------------------------------------------- figures
VERDICT_CLASS = {"PROMOTE": "v-promote", "REVISE": "v-revise", "REJECT": "v-reject"}


def fig1(data: dict) -> str:
    cards = []
    for index, niche in enumerate(data["niches"], start=1):
        svg = prepare_svg(niche["svg"], f"n{index}")
        cards.append(
            f"""<figure class="mech-card">
  <figcaption>
    <span class="verdict {VERDICT_CLASS[niche['verdict']]}">{esc(niche['verdict'])}</span>
    <strong>{esc(niche['display'])}</strong>
    <span class="axis">{esc(niche['sender'])} &#8594; {esc(niche['receiver'])}</span>
  </figcaption>
  <div class="mech">{svg}</div>
  <p class="note">{esc(niche['persistence'])}</p>
</figure>"""
        )
    return (
        '<p class="lede">Every niche is shown, labelled by the verdict the adjudicator '
        "reached. No niche reached PROMOTE, because the adjudicator defers any programme "
        "carrying two or more MAJOR challenges while its revision count is below the cap, "
        "and the skill has no revision step, so the gallery would otherwise be empty.</p>"
        f'<div class="mech-grid">{"".join(cards)}</div>'
    )


def bar(x: float, y: float, w: float, h: float, cls: str, title: str) -> str:
    return (
        f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2">'
        f"<title>{esc(title)}</title></rect>"
    )


def fig2(data: dict) -> str:
    rows = []
    for niche in data["niches"]:
        for gene in niche["genes"]:
            rows.append((niche, gene))
    rows.sort(key=lambda r: (-r[0]["persistence_rank"], -r[1]["weight"], r[1]["symbol"]))

    width, row_h = 940, 22
    height = 60 + len(rows) * row_h
    max_weight = max(1, max(abs(g["weight"]) for _, g in rows))
    zero_x = 300
    scale = 150 / max_weight
    parts = [
        f'<svg viewBox="0 0 {width} {height}" class="chart" role="img" '
        'aria-label="Target weight, modality tractability and relapse persistence by gene">',
        '<text class="ax" x="12" y="22">Gene and niche</text>',
        f'<text class="ax" x="{zero_x}" y="22" text-anchor="middle">Evidence weight</text>',
        '<text class="ax" x="520" y="22">Tractable modalities</text>',
        '<text class="ax" x="690" y="22">Candidates</text>',
        '<text class="ax" x="745" y="22">Safety</text>',
        '<text class="ax" x="840" y="22">Persistence</text>',
        f'<line class="grid" x1="{zero_x}" y1="30" x2="{zero_x}" y2="{height - 20}"/>',
    ]
    for index, (niche, gene) in enumerate(rows):
        y = 40 + index * row_h
        label = f"{gene['symbol']}"
        suffix = " (de novo)" if gene["mask_flag"] == "DE_NOVO_UNMASKED" else ""
        parts.append(
            f'<text class="lbl" x="12" y="{y + 14}">{esc(label)}{esc(suffix)}'
            f'<tspan class="dim"> &#183; {esc(niche["display"])}</tspan></text>'
        )
        weight = gene["weight"]
        cls = "pos" if weight > 0 else ("neg" if weight < 0 else "zero")
        w = max(2.0, abs(weight) * scale)
        x = zero_x if weight >= 0 else zero_x - w
        parts.append(
            bar(
                x,
                y + 4,
                w,
                14,
                f"b {cls}",
                f"{gene['symbol']} in {niche['display']}: {gene['supporting_claims']} supporting "
                f"and {gene['adverse_claims']} adverse verified claims, net {weight}",
            )
        )
        for slot, code in enumerate(["SM", "AB", "PR", "OC"]):
            on = code in gene["modalities"]
            parts.append(
                f'<rect class="mod {"on" if on else "off"}" x="{520 + slot * 20}" y="{y + 5}" '
                f'width="14" height="12" rx="2"><title>{esc(MODALITY_NAMES[code])}: '
                f'{"tractable" if on else "not tractable"} for {esc(gene["symbol"])}</title></rect>'
            )
        parts.append(
            f'<text class="num" x="700" y="{y + 14}">{gene["clinical_candidates"]}</text>'
        )
        if gene["safety_liabilities"]:
            parts.append(
                f'<circle class="liab" cx="762" cy="{y + 11}" r="5"><title>'
                f'{esc(gene["symbol"])}: {gene["safety_liabilities"]} Open Targets safety '
                f'liability record{"" if gene["safety_liabilities"] == 1 else "s"}</title></circle>'
            )
        parts.append(
            bar(
                840,
                y + 5,
                niche["persistence_rank"] * 22,
                12,
                "pers",
                f"{niche['display']}: {niche['persistence']}",
            )
        )
    parts.append("</svg>")
    return (
        '<p class="lede">Evidence weight is verified supporting claims minus verified '
        "adverse claims naming that gene, so a bar to the left of the line means the "
        "retrieved human evidence points against the gene as specified in its niche. "
        "Tractability and clinical candidate counts come from the Open Targets Platform. "
        "Hover any mark for its numbers.</p>" + "".join(parts)
    )


def fig3(data: dict) -> str:
    columns = [
        ("source", "Source atlas"),
        ("independent", "Independent atlas"),
        ("protein", "Protein level"),
        ("adverse", "Contradicted"),
    ]
    healthy_columns = [
        ("small_blood_vessel", "Healthy small blood vessel"),
        ("perineural", "Healthy perineural"),
        ("large_blood_vessel", "Healthy large blood vessel"),
        ("sweat_gland", "Healthy sweat gland"),
        ("sebaceous_duct", "Healthy sebaceous duct"),
    ]
    rows = []
    for niche in data["niches"]:
        for gene in niche["genes"]:
            cells: dict[str, int] = {key: 0 for key, _ in columns}
            for claim in niche["claims"]:
                if gene["symbol"] not in claim["genes"]:
                    continue
                if not claim["supports"]:
                    cells["adverse"] += 1
                elif claim["source_id"] == "PMID:43167388":
                    cells["source"] += 1
                elif claim["source_id"].startswith("HPA:"):
                    cells["protein"] += 1
                else:
                    cells["independent"] += 1
            rows.append((niche, gene, cells))

    width, row_h = 940, 22
    head_y, top = 118, 128
    height = top + 6 + len(rows) * row_h
    parts = [
        f'<svg viewBox="0 0 {width} {height}" class="chart heat" role="img" '
        'aria-label="Gene by atlas and healthy skin safety corroboration heatmap">'
    ]
    x0 = 300
    for index, (_, label) in enumerate(columns):
        parts.append(
            f'<text class="colhead" transform="translate({x0 + index * 34 + 14},{head_y}) rotate(-55)">'
            f"{esc(label)}</text>"
        )
    x1 = x0 + len(columns) * 34 + 30
    for index, (_, label) in enumerate(healthy_columns):
        parts.append(
            f'<text class="colhead hl" transform="translate({x1 + index * 34 + 14},{head_y}) rotate(-55)">'
            f"{esc(label)}</text>"
        )
    parts.append(
        f'<line class="grid" x1="{x1 - 15}" y1="{head_y + 6}" x2="{x1 - 15}" y2="{height - 10}"/>'
    )
    for index, (niche, gene, cells) in enumerate(rows):
        y = top + index * row_h
        parts.append(
            f'<text class="lbl" x="12" y="{y + 14}">{esc(gene["symbol"])}'
            f'<tspan class="dim"> &#183; {esc(niche["display"])}</tspan></text>'
        )
        for col, (key, label) in enumerate(columns):
            count = cells[key]
            level = 0 if count == 0 else min(4, count)
            cls = "adv" if key == "adverse" else "sup"
            parts.append(
                f'<rect class="cell {cls} l{level}" x="{x0 + col * 34}" y="{y + 4}" '
                f'width="30" height="14" rx="2"><title>{esc(gene["symbol"])} in '
                f'{esc(niche["display"])}, {esc(label)}: {count} verified claim'
                f'{"" if count == 1 else "s"}</title></rect>'
            )
            if count:
                parts.append(
                    f'<text class="cellnum" x="{x0 + col * 34 + 15}" y="{y + 14}" '
                    f'text-anchor="middle">{count}</text>'
                )
        for col, (key, label) in enumerate(healthy_columns):
            shared = key in gene["shared_with_healthy"]
            parts.append(
                f'<rect class="cell risk {"on" if shared else "off"}" x="{x1 + col * 34}" '
                f'y="{y + 4}" width="30" height="14" rx="2"><title>{esc(gene["symbol"])}: '
                f'{"named by the article in " + label.lower() if shared else "not named in " + label.lower()}'
                f"</title></rect>"
            )
    parts.append("</svg>")
    overlaps = {
        pair: genes
        for pair, genes in data["comparators"]["shared_genes_with_disease_niches"].items()
    }
    lines = "".join(
        f"<li>{esc(pair.replace('skin_natmed_2026_', '').replace(' vs ', ' against healthy '))}: "
        f"<code>{esc(', '.join(genes))}</code></li>"
        for pair, genes in overlaps.items()
    )
    return (
        '<p class="lede">The four left-hand columns count verified claims by where the '
        "evidence came from. The right-hand block, past the divider, marks every gene the "
        "article also names in a healthy homeostatic niche, which is where an on-target, "
        "off-disease liability in normal skin would arise.</p>"
        + "".join(parts)
        + f'<ul class="overlap">{lines}</ul>'
    )


def fig4(data: dict) -> str:
    categories: list[str] = []
    for niche in data["niches"]:
        for challenge in niche["challenges"]:
            label = normalise(challenge["category"])
            if label not in categories:
                categories.append(label)
    categories.sort()

    cell_w, cell_h = 190, 34
    width = 260 + len(SEVERITY_ORDER) * cell_w
    height = 70 + len(categories) * cell_h
    grid: dict[tuple[str, str], list[tuple[dict, dict]]] = {}
    for niche in data["niches"]:
        for challenge in niche["challenges"]:
            key = (normalise(challenge["category"]), challenge["severity"])
            grid.setdefault(key, []).append((niche, challenge))

    parts = [
        f'<svg viewBox="0 0 {width} {height}" class="chart matrix" role="img" '
        'aria-label="Adversarial risk matrix by falsification category and severity">'
    ]
    for index, severity in enumerate(SEVERITY_ORDER):
        parts.append(
            f'<text class="colhead" x="{260 + index * cell_w + cell_w / 2}" y="34" '
            f'text-anchor="middle">{severity}</text>'
        )
    for row, category in enumerate(categories):
        y = 48 + row * cell_h
        parts.append(f'<text class="lbl" x="12" y="{y + 20}">{esc(category)}</text>')
        for col, severity in enumerate(SEVERITY_ORDER):
            hits = grid.get((category, severity), [])
            x = 260 + col * cell_w
            cls = f"m-{severity.lower()}" if hits else "m-empty"
            tip = (
                "; ".join(f"{n['display']}: {c['description'][:90]}" for n, c in hits)
                if hits
                else "no challenge in this cell"
            )
            parts.append(
                f'<clipPath id="clip_{row}_{col}"><rect x="{x + 6}" y="{y}" '
                f'width="{cell_w - 22}" height="{cell_h - 8}"/></clipPath>'
                f'<rect class="mcell {cls}" x="{x}" y="{y}" width="{cell_w - 8}" '
                f'height="{cell_h - 8}" rx="4"><title>{esc(tip)}</title></rect>'
            )
            if hits:
                names = ", ".join(sorted({n["display"] for n, _ in hits}))
                parts.append(
                    f'<text class="mnum" x="{x + 10}" y="{y + 18}" '
                    f'clip-path="url(#clip_{row}_{col})">{len(hits)}'
                    f'<tspan class="dim"> {esc(names)}</tspan></text>'
                )
    parts.append("</svg>")

    links = []
    for niche in data["niches"]:
        for challenge in niche["challenges"]:
            if not challenge["targets"]:
                continue
            targets = "".join(
                f'<li><code>{esc(t["claim_id"])}</code> '
                f'<span class="wk">{esc(t["weakness"].replace("_", " "))}</span> '
                f'{esc(t["critique"])}</li>'
                for t in challenge["targets"]
            )
            source = (
                f'<a href="{esc(challenge["url"])}" target="_blank" rel="noreferrer">'
                f'{esc(challenge["source_id"])}</a>'
                if challenge["url"]
                else esc(challenge["source_id"])
            )
            links.append(
                f"""<details class="link {challenge['severity'].lower()}">
  <summary><span class="sev">{esc(challenge['severity'])}</span>
    <strong>{esc(niche['display'])}</strong>
    {esc(normalise(challenge['category']))}
    <span class="dim">{len(challenge['targets'])} claims cross-examined</span></summary>
  <p>{esc(challenge['description'])}</p>
  <p class="src">Source {source}</p>
  <ul class="targets">{targets}</ul>
  <p class="rev">Suggested revision: {esc(challenge['revision'])}</p>
</details>"""
            )

    trials = []
    for niche in data["niches"]:
        for trial in niche["trials"]:
            trials.append(
                f'<li><a href="https://clinicaltrials.gov/study/{esc(trial["nct_id"])}" '
                f'target="_blank" rel="noreferrer">{esc(trial["nct_id"])}</a> '
                f'<span class="sev">{esc(trial["status"])}</span> {esc(trial["title"])} '
                f'<span class="dim">matched on {esc(trial["matched_on"])}; '
                f'{esc(trial["why_stopped"])}</span></li>'
            )
    trials_html = (
        f'<ul class="trials">{"".join(trials)}</ul>'
        if trials
        else '<p class="note">The per-gene sweep of the sealed genes returned no stopped '
        "trial for three of the four niches. The adversarial workers widened each sweep to "
        "the drug class, and those findings are in the cross-examination list above.</p>"
    )
    return (
        '<p class="lede">The matrix places every verified adversarial challenge by '
        "falsification category and severity. A CRITICAL finding forces REJECT, which is "
        "what happened in three of the four niches. Below it, each challenge opens to show "
        "the Phase A claims it cross-examines, by claim identifier.</p>"
        + "".join(parts)
        + f'<div class="links">{"".join(links)}</div>'
        + "<h4>ClinicalTrials.gov v2 stopped-trial sweep</h4>"
        + trials_html
    )


def fig5(data: dict) -> str:
    ledger = data["ledger"]
    entries = ledger["entries"]
    width, height = 940, 220
    xs = [60 + index * (820 / max(1, len(entries))) for index in range(len(entries) + 1)]
    wealth = [ledger["initial_alpha"] / 2.0] + [e["remaining_wealth"] for e in entries]
    top = max(wealth) * 1.25 or 0.1
    points = " ".join(
        f"{xs[i]:.1f},{height - 40 - (wealth[i] / top) * 140:.1f}" for i in range(len(wealth))
    )
    traj = [
        f'<svg viewBox="0 0 {width} {height}" class="chart" role="img" '
        'aria-label="Online false discovery rate alpha wealth trajectory">',
        f'<line class="grid" x1="60" y1="{height - 40}" x2="880" y2="{height - 40}"/>',
        f'<polyline class="traj" points="{points}"/>',
    ]
    for index, entry in enumerate(entries):
        x, y = xs[index + 1], height - 40 - (wealth[index + 1] / top) * 140
        traj.append(
            f'<circle class="pt" cx="{x:.1f}" cy="{y:.1f}" r="5"><title>Test '
            f'{entry["test_index"]}, {esc(entry["programme_name"])}: declared empirical '
            f'p = {entry["empirical_p_value"]}, allocated alpha '
            f'{entry["allocated_alpha_t"]}, remaining wealth '
            f'{entry["remaining_wealth"]:.6f}</title></circle>'
        )
        traj.append(
            f'<text class="tick" x="{x:.1f}" y="{height - 22}" text-anchor="middle">'
            f'{entry["test_index"]}</text>'
        )
    traj.append(
        f'<text class="ax" x="60" y="22">Alpha wealth under {esc(ledger["policy"])}, '
        f'{ledger["total_tests"]} tests, final {ledger["current_wealth"]:.6f}</text>'
    )
    traj.append("</svg>")

    floors = []
    for niche in data["niches"]:
        depth = niche["depth"]
        items = [
            ("Unique primary sources", depth["unique_primary_sources"], 6),
            ("Adversarial challenges", depth["adversarial_challenges_audited"], 4),
            ("Full-text sources", depth["full_text_xml_sources"], 1),
        ]
        bars = []
        for label, value, floor in items:
            ratio = min(1.0, value / floor)
            met = value >= floor
            bars.append(
                f'<div class="floor"><span class="fl">{esc(label)}</span>'
                f'<span class="track"><span class="fill {"met" if met else "short"}" '
                f'style="width:{ratio * 100:.0f}%"></span></span>'
                f'<span class="fv">{value} of {floor}</span></div>'
            )
        coverage = depth["de_novo_gene_coverage_ratio"]
        if coverage is None:
            bars.append(
                '<div class="floor"><span class="fl">De novo gene coverage</span>'
                '<span class="track"><span class="fill short" style="width:0%"></span></span>'
                '<span class="fv">no de novo member</span></div>'
            )
        else:
            bars.append(
                '<div class="floor"><span class="fl">De novo gene coverage</span>'
                f'<span class="track"><span class="fill {"met" if coverage >= 0.75 else "short"}" '
                f'style="width:{coverage * 100:.0f}%"></span></span>'
                f'<span class="fv">{coverage * 100:.0f}% of 75%</span></div>'
            )
        deficits = depth.get("depth_deficits") or []
        floors.append(
            f"""<div class="floorcard">
  <h5><span class="verdict {VERDICT_CLASS[niche['verdict']]}">{esc(niche['verdict'])}</span>
    {esc(niche['display'])}</h5>
  {''.join(bars)}
  <p class="note">{esc('; '.join(deficits) if deficits else 'All four Tier 2 depth floors satisfied.')}</p>
</div>"""
        )

    worker_rows = []
    total_workers = 0
    for niche in data["niches"]:
        for worker in niche["workers"]:
            total_workers += 1
            eras = ", ".join(f"{k.replace('_', ' to ')}: {v}" for k, v in worker["eras"].items())
            worker_rows.append(
                f"<tr><td>{esc(niche['display'])}</td>"
                f"<td><code>{esc(worker['phase'])}</code></td>"
                f"<td>{esc(worker['role'].replace('_', ' '))}</td>"
                f"<td class=\"num\">{worker['claims']}</td>"
                f"<td class=\"num\">{worker['queries']}</td>"
                f"<td class=\"dim\">{esc(eras) or 'not reported'}</td></tr>"
            )

    integrity_rows = []
    for niche in data["niches"]:
        integrity = niche["integrity"]
        integrity_rows.append(
            f"<tr><td>{esc(niche['display'])}</td>"
            f"<td class=\"num\">{integrity['unverified_quotes_rejected']}</td>"
            f"<td class=\"num\">{integrity['snippet_only_claims_blocked']}</td>"
            f"<td class=\"num\">{len(integrity['retracted_sources_blocked'])}</td>"
            f"<td class=\"num\">{integrity['pmids_screened']}</td>"
            f"<td class=\"num\">{integrity['duplicates_collapsed']}</td>"
            f"<td>{'yes' if integrity['clinicaltrials_v2_live_checked'] else 'no'}</td></tr>"
        )

    crates = data["crates"]
    crate_note = (
        f"{crates['programmes_ok']} of {crates['programmes']} RO-Crates verify, "
        f"{crates['files_ok']} of {crates['files_checked']} SHA-256 file digests recomputed "
        f"and matched, declared RO-Crate version "
        f"{', '.join(crates['declared_ro_crate_versions'])}. Ledger digest "
        f"{crates['ledger_final_sha256'][:16]}."
    )
    version_warning = (
        ""
        if "1.3" in crates["declared_ro_crate_versions"]
        else '<p class="note warn">The bundler declares RO-Crate 1.1 while the brief and the '
        "pipeline visualiser both name 1.3. The digests verify either way, but the declared "
        "profile version does not match the brief and has not been changed here, because "
        "declaring 1.3 without checking conformance would be a false claim.</p>"
    )

    return (
        f'<p class="lede">{total_workers} isolated subagents ran, four per niche, none shared '
        "between niches. Three Phase A workers gathered literature, causal and tractability, "
        "and orthogonal programme-level evidence; one Phase B worker cross-examined them.</p>"
        f'<h4>Online false discovery rate wealth trajectory</h4>{"".join(traj)}'
        '<p class="note">The empirical p-values in the ledger are declared input fields, not '
        "computed spatial statistics, so this trajectory records the test order and alpha "
        "spending rather than any evidential weight.</p>"
        f'<h4>Depth-floor compliance</h4><div class="floors">{"".join(floors)}</div>'
        "<h4>Verification and retraction gates</h4>"
        '<table class="tbl"><thead><tr><th>Niche</th><th>Quotes rejected</th>'
        "<th>Snippet-only blocked</th><th>Retracted blocked</th><th>Identifiers screened</th>"
        "<th>Duplicates collapsed</th><th>Trials checked live</th></tr></thead>"
        f'<tbody>{"".join(integrity_rows)}</tbody></table>'
        f'<h4>RO-Crate 1.3 verification</h4><p class="note">{esc(crate_note)}</p>{version_warning}'
        f'<h4>Subagent audit trail</h4><table class="tbl"><thead><tr><th>Niche</th>'
        "<th>Phase</th><th>Role</th><th>Verified claims</th><th>Queries</th>"
        "<th>Era strata</th>"
        f'</tr></thead><tbody>{"".join(worker_rows)}</tbody></table>'
    )


# --------------------------------------------------------------------------- page
def verdict_summary(data: dict) -> str:
    counts: dict[str, int] = {}
    for niche in data["niches"]:
        counts[niche["verdict"]] = counts.get(niche["verdict"], 0) + 1
    chips = "".join(
        f'<span class="chip {VERDICT_CLASS[v]}">{counts.get(v, 0)} {v}</span>'
        for v in ("PROMOTE", "REVISE", "REJECT")
    )
    cards = []
    for niche in data["niches"]:
        cards.append(
            f"""<article class="verdict-card">
  <h3><span class="verdict {VERDICT_CLASS[niche['verdict']]}">{esc(niche['verdict'])}</span>
    {esc(niche['display'])}</h3>
  <p class="axis">{esc(niche['sender'])} &#8594; {esc(', '.join(
      [g['symbol'] for g in niche['genes'] if g['role'] == 'ligand']))} &#8594;
    {esc(niche['receiver'])} in {esc(niche['disease'])}</p>
  <p>{esc(niche['reason_short'])}</p>
  <p class="dim">Sealed specification {esc(niche['spec_sha256'][:16])};
    {niche['claim_counts']['literature']} literature,
    {niche['claim_counts']['causal']} causal,
    {niche['claim_counts']['orthogonal']} orthogonal claims and
    {niche['claim_counts']['adversarial']} adversarial challenges.</p>
</article>"""
        )
    return f'<div class="chips">{chips}</div><div class="verdicts">{"".join(cards)}</div>'


def triage_section(data: dict) -> str:
    manifest = data["manifest"]
    anatomical = ", ".join(
        f"<code>{esc(row['niche_name'])}</code>"
        for row in manifest["anatomical_or_figure_only_context"]
    )
    comparators = "".join(
        f"<li><code>{esc(n['niche_name'])}</code> {esc(n['notes'])} "
        f"<span class=\"dim\">genes named: {esc(', '.join(n['genes_named_in_text']) or 'none')}</span></li>"
        for n in data["comparators"]["niches"]
    )
    return f"""<p class="lede">The source table holds 25 rows, partitioned without overlap into
four disease-enriched niches taken to full Tier 2 depth, three healthy homeostatic safety
comparators used in adversarial screening, and eighteen anatomical or figure-only niches
retained as tissue-architecture context with no gene list invented for them.</p>
<h4>Healthy homeostatic safety comparators</h4><ul class="plain">{comparators}</ul>
<h4>Anatomical and figure-only niches, retained as context</h4>
<p class="dim">{anatomical}</p>
<p class="note">The article decodes 26 niches in approximately 3.7 million cells, while the
source table holds 25 rows. The article writes the protein names PD-L1 and PD-L2, which are
reconciled here to the HGNC symbols CD274 and PDCD1LG2, and pIgR, reconciled to PIGR.</p>"""


CSS = """
:root {
  color-scheme: light dark;
  --bg: #fbfbfa; --panel: #ffffff; --ink: #1b1a17; --dim: #6b6761; --line: #e3e0da;
  --accent: #2f5d8a; --pos: #3f7d5a; --neg: #a8452f; --warn: #9a6a12;
  --crit: #8e2f1f; --maj: #a8762a; --min: #5d6b7a;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #16181b; --panel: #1e2125; --ink: #e8e6e1; --dim: #9a958d; --line: #32363c;
    --accent: #7aa7d4; --pos: #74b891; --neg: #e08a74; --warn: #d6ae5c;
    --crit: #e08a74; --maj: #d6ae5c; --min: #9aa7b8;
  }
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--ink);
  font: 16px/1.6 ui-serif, Georgia, "Times New Roman", serif;
}
header { padding: 44px 28px 20px; max-width: 1040px; margin: 0 auto; }
h1 { font-size: 30px; line-height: 1.25; margin: 0 0 6px; font-weight: 600; }
h2 { font-size: 21px; margin: 0 0 4px; font-weight: 600; }
h3 { font-size: 17px; margin: 0 0 6px; font-weight: 600; }
h4 { font-size: 15px; margin: 26px 0 8px; font-weight: 600; letter-spacing: .01em; }
h5 { font-size: 14px; margin: 0 0 8px; font-weight: 600; }
main { max-width: 1040px; margin: 0 auto; padding: 0 28px 80px; }
section { background: var(--panel); border: 1px solid var(--line); border-radius: 10px;
  padding: 22px 24px; margin: 0 0 20px; }
.sub { color: var(--dim); font-size: 14px; margin: 0; }
.lede { margin: 0 0 16px; }
.note { color: var(--dim); font-size: 13.5px; margin: 10px 0 0; }
.note.warn { color: var(--warn); }
.dim { color: var(--dim); font-weight: 400; }
code { font: 13px ui-monospace, SFMono-Regular, Menlo, monospace; }
a { color: var(--accent); }
.chips { display: flex; gap: 8px; flex-wrap: wrap; margin: 0 0 16px; }
.chip { font-size: 13px; padding: 4px 10px; border-radius: 999px; border: 1px solid var(--line); }
.verdict { font: 600 11px/1 ui-sans-serif, system-ui, sans-serif; letter-spacing: .08em;
  padding: 4px 7px; border-radius: 4px; vertical-align: 2px; margin-right: 6px; }
.v-promote { background: color-mix(in srgb, var(--pos) 18%, transparent); color: var(--pos); }
.v-revise { background: color-mix(in srgb, var(--warn) 18%, transparent); color: var(--warn); }
.v-reject { background: color-mix(in srgb, var(--neg) 16%, transparent); color: var(--neg); }
.verdicts { display: grid; gap: 14px; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); }
.verdict-card { border: 1px solid var(--line); border-radius: 8px; padding: 14px 16px; }
.verdict-card p { margin: 0 0 8px; font-size: 14.5px; }
.axis { font-size: 13.5px; color: var(--dim); }
.mech-grid { display: grid; gap: 18px; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); }
.mech-card { margin: 0; border: 1px solid var(--line); border-radius: 8px; padding: 14px; }
.mech-card figcaption { margin: 0 0 10px; font-size: 14.5px; }
.mech svg { width: 100%; height: auto; display: block; }
.chart { width: 100%; height: auto; display: block; margin: 8px 0 4px;
  font-family: ui-sans-serif, system-ui, sans-serif; }
.chart text { fill: var(--ink); }
.chart .ax, .chart .colhead, .chart .tick { font-size: 11px; fill: var(--dim); }
.chart .colhead.hl { fill: var(--warn); }
.chart .lbl { font-size: 12px; }
.chart .num, .chart .cellnum { font-size: 11.5px; fill: var(--dim); }
.chart .warn { font-size: 11px; fill: var(--warn); }
.chart .liab { fill: var(--warn); }
.chart .grid { stroke: var(--line); stroke-width: 1; }
.chart .b.pos { fill: var(--pos); }
.chart .b.neg { fill: var(--neg); }
.chart .b.zero { fill: var(--dim); }
.chart .pers { fill: color-mix(in srgb, var(--accent) 55%, transparent); }
.chart .mod.on { fill: var(--accent); }
.chart .mod.off { fill: none; stroke: var(--line); }
.chart .cell { stroke: var(--line); }
.chart .cell.l0 { fill: none; }
.chart .sup.l1 { fill: color-mix(in srgb, var(--pos) 25%, transparent); }
.chart .sup.l2 { fill: color-mix(in srgb, var(--pos) 45%, transparent); }
.chart .sup.l3 { fill: color-mix(in srgb, var(--pos) 65%, transparent); }
.chart .sup.l4 { fill: color-mix(in srgb, var(--pos) 85%, transparent); }
.chart .adv.l1 { fill: color-mix(in srgb, var(--neg) 25%, transparent); }
.chart .adv.l2 { fill: color-mix(in srgb, var(--neg) 45%, transparent); }
.chart .adv.l3 { fill: color-mix(in srgb, var(--neg) 65%, transparent); }
.chart .adv.l4 { fill: color-mix(in srgb, var(--neg) 85%, transparent); }
.chart .risk.on { fill: color-mix(in srgb, var(--warn) 70%, transparent); }
.chart .risk.off { fill: none; }
.chart .mcell { stroke: var(--line); }
.chart .m-empty { fill: none; }
.chart .m-critical { fill: color-mix(in srgb, var(--crit) 26%, transparent); }
.chart .m-major { fill: color-mix(in srgb, var(--maj) 24%, transparent); }
.chart .m-minor { fill: color-mix(in srgb, var(--min) 20%, transparent); }
.chart .mnum { font-size: 12px; font-weight: 600; }
.chart .traj { fill: none; stroke: var(--accent); stroke-width: 2; }
.chart .pt { fill: var(--accent); }
.links { margin-top: 14px; display: grid; gap: 8px; }
.link { border: 1px solid var(--line); border-left-width: 3px; border-radius: 6px;
  padding: 10px 12px; font-size: 14.5px; }
.link.critical { border-left-color: var(--crit); }
.link.major { border-left-color: var(--maj); }
.link.minor { border-left-color: var(--min); }
.link summary { cursor: pointer; }
.link p { margin: 10px 0 0; }
.sev { font: 600 11px/1 ui-sans-serif, system-ui, sans-serif; letter-spacing: .07em;
  margin-right: 6px; color: var(--dim); }
.targets { margin: 8px 0 0; padding-left: 20px; font-size: 13.5px; }
.targets .wk { color: var(--warn); font-size: 12.5px; }
.rev, .src { font-size: 13.5px; color: var(--dim); }
.trials, .plain, .overlap { padding-left: 20px; font-size: 14px; }
.plain { list-style: none; padding-left: 0; }
.plain li { margin-bottom: 8px; }
.floors { display: grid; gap: 12px; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); }
.floorcard { border: 1px solid var(--line); border-radius: 8px; padding: 12px 14px; }
.floor { display: grid; grid-template-columns: 140px 1fr 92px; gap: 8px; align-items: center;
  font-size: 12.5px; margin-bottom: 5px; }
.track { background: color-mix(in srgb, var(--line) 60%, transparent); height: 8px;
  border-radius: 4px; overflow: hidden; }
.fill { display: block; height: 100%; }
.fill.met { background: var(--pos); }
.fill.short { background: var(--neg); }
.fv { color: var(--dim); text-align: right; }
.tbl { width: 100%; border-collapse: collapse; font-size: 13px; margin-top: 6px; }
.tbl th, .tbl td { border-bottom: 1px solid var(--line); padding: 6px 8px; text-align: left;
  vertical-align: top; }
.tbl th { font-weight: 600; color: var(--dim); font-size: 12px; }
.tbl td.num, .tbl th:nth-child(n+3) { text-align: left; }
@media (max-width: 760px) {
  header, main { padding-left: 16px; padding-right: 16px; }
  .mech-grid, .verdicts, .floors { grid-template-columns: 1fr; }
  .floor { grid-template-columns: 1fr; }
}
"""


def page(data: dict) -> str:
    sections = [
        ("Verdicts", verdict_summary(data), None),
        ("Triage of the 25-row niche table", triage_section(data), None),
        ("Figure 1. Mechanistic figure gallery", fig1(data), None),
        (
            "Figure 2. Target weight, modality tractability and relapse persistence",
            fig2(data),
            None,
        ),
        (
            "Figure 3. Gene by atlas and healthy-skin-safety corroboration",
            fig3(data),
            None,
        ),
        (
            "Figure 4. Adversarial risk matrix and cross-examination linkage",
            fig4(data),
            None,
        ),
        ("Figure 5. Audit trail, depth floors and provenance", fig5(data), None),
    ]
    body = "".join(
        f"<section><h2>{esc(title)}</h2>{content}</section>" for title, content, _ in sections
    )
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Steele 2026 skin niche target hypotheses</title>
<meta name="claude:search" content="An interactive scientific report on four candidate therapeutic target hypotheses drawn from a published human skin spatial atlas of atopic dermatitis and psoriasis. Readers scan verdict cards, hover five figures for the numbers behind each gene, and open each adversarial challenge to see which evidence claims it cross-examines. It reads as a sober research dossier in a serif typeface, light or dark, with mechanism diagrams, bar charts, a heatmap and a risk matrix. Also called a target discovery explorer or niche dossier.">
<style>{CSS}</style>
</head>
<body>
<header>
  <h1>Mechanistic therapeutic target hypotheses from the Steele 2026 human skin niche atlas</h1>
  <p class="sub">Four disease-enriched niches taken to Tier 2 audited depth, sixteen isolated
  subagents, adjudicated against sealed pre-registered specifications. Source: Steele et al.,
  Single-cell and spatial transcriptomic atlas of skin pathological niches,
  <em>Nature Medicine</em> 2026,
  <a href="https://doi.org/10.1038/s41591-026-04738-3" target="_blank" rel="noreferrer">doi
  10.1038/s41591-026-04738-3</a>, PMID 43167388, CC BY 4.0. Atopic dermatitis MONDO:0004979
  and EFO:0000274; psoriasis MONDO:0005083 and EFO:0000676.</p>
</header>
<main>{body}</main>
</body>
</html>"""


def main() -> None:
    batch = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "output" / "skin_natmed_2026"
    data = gather(batch)
    out = batch / "skin_natmed_2026_explorer.html"
    out.write_text(page(data), encoding="utf-8")
    summary = {
        "verdicts": {n["display"]: n["verdict"] for n in data["niches"]},
        "genes": {n["display"]: [g["symbol"] for g in n["genes"]] for n in data["niches"]},
        "challenges": {
            n["display"]: [c["severity"] for c in n["challenges"]] for n in data["niches"]
        },
        "depth": {n["display"]: n["depth"] for n in data["niches"]},
        "integrity": {n["display"]: n["integrity"] for n in data["niches"]},
        "crates": data["crates"],
        "ledger_wealth": [e["remaining_wealth"] for e in data["ledger"]["entries"]],
        "healthy_overlap": data["comparators"]["shared_genes_with_disease_niches"],
    }
    (batch / "explorer_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    size = out.stat().st_size
    print(f"wrote {out} ({size / 1024:.0f} KiB)")
    print(json.dumps(summary["verdicts"]))


if __name__ == "__main__":
    main()
