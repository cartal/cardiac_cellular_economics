"""Registry evidence claims, built from the prefetch by script instead of by a worker.

OmniPath edges, SIGNOR edges and Open Targets records are already in
prefetch.json. A Phase A worker used to retype them as evidence claims, which
costs output tokens and adds no judgement: the facts are fixed and the
interpretation is the same every time (these sources restate the prior mask and
carry no cell-type resolution). This module writes them once, deterministically,
in the schema the verifier already accepts. Every verbatim quote is a substring
of its source passage by construction.

  python3 -I scripts/batch_25/registry_claims.py output/batch_25/11_hbc_cxcl13_cxcr5_gp

writes registry_claims.json next to the prefetch. assemble_and_run.py appends
those claims to the causal claims, after the worker's own, so the worker's
claim ids (deep_causal_001 and so on) do not move.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

MAX_OPEN_TARGETS_CLAIMS = 3


def _brief(programme_dir: Path) -> dict[str, Any]:
    return json.loads((programme_dir / "research_brief.json").read_text(encoding="utf-8"))


def _prefetch(programme_dir: Path) -> dict[str, Any]:
    return json.loads((programme_dir / "prefetch.json").read_text(encoding="utf-8"))


def _omnipath_claim(edges: list[dict[str, Any]], ligands: list[str]) -> dict[str, Any] | None:
    rows = [e for e in edges if e.get("source") in ligands]
    if not rows:
        return None
    header = "source_genesymbol\ttarget_genesymbol\tkind\tis_stimulation\tis_inhibition\tcuration_effort"
    lines = [
        f"{e['source']}\t{e['target']}\t{e['kind']}\t{e['is_stimulation']}\t{e['is_inhibition']}\t{e['curation_effort']}"
        for e in rows
    ]
    passage = (
        "OmniPath interactions (license=commercial), directed edges from the programme ligand "
        "to the programme receptors (prefetch.json omnipath_edges):\n" + header + "\n" + "\n".join(lines)
    )
    stimulatory = sorted({e["target"] for e in rows if e["is_stimulation"]})
    unsigned = sorted({e["target"] for e in rows if not e["is_stimulation"] and not e["is_inhibition"]})
    text = (
        f"OmniPath (license=commercial) holds {len(rows)} directed edges from {', '.join(ligands)} to the "
        f"programme receptors; {len(stimulatory)} are stimulatory ({', '.join(stimulatory) or 'none'}) and "
        f"{len(unsigned)} carry no sign ({', '.join(unsigned) or 'none'}). This restates the prior mask and "
        "carries no sender or receiver cell-type resolution, so it is not independent evidence."
    )
    return {
        "source_type": "database",
        "source_id": f"OmniPath:interactions/{ligands[0]}",
        "title": f"OmniPath ligand-receptor edges for {', '.join(ligands)} (license=commercial)",
        "claim_text": text,
        "verbatim_quote": lines[0],
        "source_passage": passage,
        "retrieval_depth": "registry_record",
        "confidence": 0.3,
        "target_genes": sorted({e["source"] for e in rows} | {e["target"] for e in rows}),
        "target_cell_types": [],
        "circularity_flag": "PRIOR_RECOVERY",
    }


def _signor_claim(edges: list[dict[str, Any]]) -> dict[str, Any] | None:
    usable = [e for e in edges if (e.get("sentence") or "").strip()]
    if not usable:
        return None
    best = max(usable, key=lambda e: len(e["sentence"]))
    sentence = best["sentence"].strip()
    quote = sentence if len(sentence) <= 280 else sentence.split(". ")[0].strip()
    passage = (
        f"SIGNOR 4.0 record {best['signor_id']} | regulator: {best['source']} | target: {best['target']} | "
        f"mechanism: {best['mechanism']} | effect: {best['effect']} | cell: {best.get('cell') or 'not stated'} | "
        f"PMID {best['pmid']} | curated sentence: {sentence}"
    )
    genes = sorted({g for e in usable for g in (e["source"], e["target"])})
    text = (
        f"SIGNOR 4.0 records {len(edges)} curated directed edges among the programme genes, for example "
        f"{best['source']} to {best['target']} ({best['effect']}). This restates the prior mask, with no "
        "cell-type resolution, so it is not independent evidence."
    )
    return {
        "source_type": "signor",
        "source_id": best["signor_id"],
        "title": f"SIGNOR 4.0 causal interaction {best['source']} -> {best['target']} (PMID:{best['pmid']})",
        "claim_text": text,
        "verbatim_quote": quote,
        "source_passage": passage,
        "retrieval_depth": "registry_record",
        "confidence": 0.3,
        "target_genes": genes,
        "target_cell_types": [],
        "circularity_flag": "PRIOR_RECOVERY",
    }


def _ot_line(symbol: str, rec: dict[str, Any]) -> tuple[str, str, str]:
    """Return (full line, tractability fragment, candidate fragment) for one target."""
    trac = rec.get("tractability_true") or {}
    modalities = "; ".join(f"{m} [{', '.join(v)}]" for m, v in trac.items()) or "none recorded"
    tractability = f"tractability {modalities}"
    cands = rec.get("clinical_candidates") or []
    shown = ", ".join(
        f"{c['drug']} ({c['stage']}; in this indication: {c['in_indication']})" for c in cands[:12]
    )
    n = rec.get("n_clinical_candidates", len(cands))
    candidate_text = f"clinical candidates n={n}: {shown or 'none'}"
    line = (
        f"{symbol} ({rec.get('approved_name', symbol)}, {rec.get('ensembl_id', 'no Ensembl id')}): "
        f"{tractability}; {candidate_text}; safety liabilities recorded: {len(rec.get('safety_liabilities') or [])}"
    )
    return line, tractability, candidate_text


def _open_targets_claims(ot: dict[str, Any], brief: dict[str, Any]) -> list[dict[str, Any]]:
    usable = {s: r for s, r in ot.items() if isinstance(r, dict) and "error" not in r}
    if not usable:
        return []
    context = (
        "Open Targets Platform v4 target record (drugAndClinicalCandidates; disease context "
        f"{brief['disease_label']} {brief['disease_efo_id']})."
    )
    caveat = (
        "Absence of safety records is absence of records, not clearance, and an Open Targets record is "
        "target-level, so it says nothing about which cell type carries the target."
    )
    ranked = sorted(usable, key=lambda s: -(usable[s].get("n_clinical_candidates") or 0))
    featured = [s for s in ranked if (usable[s].get("n_clinical_candidates") or 0) > 0][:MAX_OPEN_TARGETS_CLAIMS]
    rest = [s for s in usable if s not in featured]
    claims: list[dict[str, Any]] = []
    for symbol in featured:
        rec = usable[symbol]
        line, tractability, candidate_text = _ot_line(symbol, rec)
        in_ind = [c["drug"] for c in rec.get("clinical_candidates", []) if c.get("in_indication")]
        indication = (
            f"{', '.join(in_ind)} flagged in this indication"
            if in_ind
            else "no candidate flagged in this indication"
        )
        claims.append(
            {
                "source_type": "opentargets",
                "source_id": f"OpenTargets:{rec.get('ensembl_id', symbol)}",
                "title": f"Open Targets Platform: {symbol} tractability and clinical candidates",
                "claim_text": (
                    f"{symbol} has {rec.get('n_clinical_candidates', 0)} clinical candidates ({indication}). {caveat}"
                ),
                "verbatim_quote": f"{tractability}; {candidate_text.split(': ')[0]}",
                "source_passage": f"{context} {line}",
                "retrieval_depth": "registry_record",
                "confidence": 0.5,
                "target_genes": [symbol],
                "target_cell_types": [],
            }
        )
    if rest:
        lines = [_ot_line(s, usable[s])[0] for s in rest]
        first = _ot_line(rest[0], usable[rest[0]])
        claims.append(
            {
                "source_type": "opentargets",
                "source_id": "OpenTargets:" + "+".join(usable[s].get("ensembl_id", s) for s in rest[:3]),
                "title": "Open Targets Platform: remaining programme genes, tractability and clinical candidates",
                "claim_text": (
                    f"{', '.join(rest)} have no clinical candidate recorded in Open Targets, so there is no "
                    f"clinical precedence for them in this indication. {caveat}"
                ),
                "verbatim_quote": first[1],
                "source_passage": f"{context} " + " ".join(lines),
                "retrieval_depth": "registry_record",
                "confidence": 0.5,
                "target_genes": list(rest),
                "target_cell_types": [],
            }
        )
    return claims


def build_registry_claims(programme_dir: Path) -> list[dict[str, Any]]:
    brief = _brief(programme_dir)
    pre = _prefetch(programme_dir)
    claims: list[dict[str, Any]] = []
    for claim in (
        _omnipath_claim(pre.get("omnipath_edges", []), brief["mediating_ligands"]),
        _signor_claim(pre.get("signor_edges", [])),
    ):
        if claim:
            claims.append(claim)
    claims.extend(_open_targets_claims(pre.get("opentargets", {}) or {}, brief))
    for claim in claims:
        if claim["verbatim_quote"] not in claim["source_passage"]:
            raise ValueError(f"quote not in passage for {claim['source_id']}")
    return claims


def main() -> None:
    for arg in sys.argv[1:]:
        programme_dir = Path(arg)
        claims = build_registry_claims(programme_dir)
        (programme_dir / "registry_claims.json").write_text(
            json.dumps({"causal_claims": claims}, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        print(f"{programme_dir.name}: {len(claims)} registry claims")


if __name__ == "__main__":
    main()
