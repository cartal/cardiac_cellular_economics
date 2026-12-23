"""Seal one programme's PreRegisteredTestSpec before any evidence is gathered.

Writes the sealed specification and a research brief for the four Tier 2
subagents. The brief is derived entirely from the fixture and the sealed spec,
so a subagent cannot widen its own remit.

Usage: python3 scripts/batch_25/seal_spec.py <fixture> <out_dir> [--require-de-novo]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec


def main() -> None:
    fixture_path = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)

    # The 25 breast and lung fixtures carry no add-on gene programme, because no
    # trained NicheCompass model was available, so the de novo coverage floor is
    # waived by default and the waiver is sealed into the digest. A run set whose
    # fixtures do carry de novo members, such as the Steele 2026 skin niches,
    # passes --require-de-novo so that the floor is enforced and any niche
    # without such a member records the deficit rather than having it waived.
    require_de_novo = "--require-de-novo" in sys.argv[3:]

    nc_input = load_fixture(fixture_path)
    spec = compile_and_seal_spec(nc_input, require_de_novo_addon_programme=require_de_novo)
    assert spec.verify_hash()

    (out_dir / "pre_registered_spec.json").write_text(
        spec.model_dump_json(indent=2), encoding="utf-8"
    )

    q = spec.quadruple
    brief = {
        "spec_sha256": spec.canonical_sha256,
        "fixture": str(fixture_path),
        "niche_name": q.niche_name,
        "programme_name": q.programme_name,
        "sender_cell_type": q.sender_cell_type,
        "receiver_cell_type": q.receiver_cell_type,
        "mediating_ligands": q.mediating_ligands,
        "mediating_receptors": q.mediating_receptors,
        "downstream_prior_targets": q.downstream_prior_targets,
        "downstream_de_novo_targets": q.downstream_de_novo_targets,
        "disease_label": q.disease_label,
        "disease_efo_id": q.disease_efo_id,
        "disease_mondo_id": q.disease_mondo_id,
        "platform": nc_input.fixture_metadata.platform,
        "prior_mask": nc_input.gene_programmes[0].prior_mask_sources,
        "depth_floors": {
            "min_unique_primary_pmids": spec.min_unique_primary_pmids,
            "min_full_text_sources": spec.min_full_text_sources,
            "min_adversarial_challenges_audited": spec.min_adversarial_challenges_audited,
            "min_orthogonal_programme_hits": spec.min_orthogonal_programme_hits,
            "require_de_novo_addon_programme": spec.require_de_novo_addon_programme,
        },
    }
    (out_dir / "research_brief.json").write_text(
        json.dumps(brief, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps({"spec_sha256": spec.canonical_sha256, "brief": str(out_dir / "research_brief.json")}))


if __name__ == "__main__":
    main()
