"""A compact table of the Phase A claims, for the Phase B cross-examiner.

The cross-examiner used to read three full Phase A files, passages included, to
find the claims worth attacking. This writes one short table instead: claim id,
source, depth, direction, circularity flag and the claim text, with the quote
cut short. The full passage stays in the Phase A file for any claim the
cross-examiner wants to open.

  python3 -I scripts/batch_25/claim_table.py output/batch_25/11_hbc_cxcl13_cxcr5_gp

writes phase_a_claim_table.md. Claim ids follow file order and, for causal
claims, continue into registry_claims.json when it exists, which is the same
order assemble_and_run.py uses.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

FILES = (
    ("phase_a_literature.json", "literature_claims", "deep_lit_"),
    ("phase_a_causal.json", "causal_claims", "deep_causal_"),
    ("phase_a_orthogonal.json", "orthogonal_claims", "deep_orth_"),
)
QUOTE_CHARS = 140


def _load(path: Path, key: str) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {key: []}


def build_table(programme_dir: Path) -> str:
    lines = [
        f"# Phase A claim table: {programme_dir.name}",
        "",
        "Claim ids follow file order. `supports` is the worker's own direction call "
        "(`no` means the claim argues against the hypothesis; `yes` includes unset). "
        "Open the Phase A file for a claim's full source passage.",
        "",
        "| id | source | depth | supports | flag | genes | claim | quote start |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    counter_evidence: list[Any] = []
    for fname, key, prefix in FILES:
        payload = _load(programme_dir / fname, key)
        claims = list(payload.get(key, []))
        counter_evidence.extend(payload.get("counter_evidence_for_phase_b", []) or [])
        if key == "causal_claims":
            claims += _load(programme_dir / "registry_claims.json", key).get(key, [])
        for idx, c in enumerate(claims, start=1):
            supports = "no" if c.get("supports_mechanism") is False else "yes"
            quote = " ".join(str(c.get("verbatim_quote", "")).split())[:QUOTE_CHARS]
            text = " ".join(str(c.get("claim_text", "")).split()).replace("|", "/")
            lines.append(
                f"| {prefix}{idx:03d} | {c.get('source_id', '')} | {c.get('retrieval_depth', '')} | {supports} "
                f"| {c.get('circularity_flag', '') or ''} | {','.join(c.get('target_genes', []))} | {text} "
                f"| {quote.replace('|', '/')} |"
            )
    if counter_evidence:
        lines += ["", "## Counter-evidence the Phase A workers asked you to examine", ""]
        lines += [f"- {json.dumps(item, ensure_ascii=False)}" for item in counter_evidence]
    return "\n".join(lines) + "\n"


def main() -> None:
    for arg in sys.argv[1:]:
        programme_dir = Path(arg)
        table = build_table(programme_dir)
        (programme_dir / "phase_a_claim_table.md").write_text(table, encoding="utf-8")
        print(f"{programme_dir.name}: {len(table.splitlines())} lines, {len(table)} characters")


if __name__ == "__main__":
    main()
