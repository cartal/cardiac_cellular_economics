"""Deterministic assembly runner for the Antigravity NicheCompass Skill.

Takes a NicheCompass aggregate JSON fixture plus a deep-research evidence bundle
produced by Antigravity's parallel Gemini research subagents, runs deterministic
verbatim-quote substring verification, enforces commercial licence guardrails,
seals the SHA-256 pre-registered test specification, runs the rule-bound
adjudicator, and renders:
  - output/report.html (interactive target hypothesis explorer)
  - output/mechanism_figure.svg & output/mechanism_figure.png (BioRender-style)
  - output/dossier.json & output/dossier.md
  - output/online_fdr_ledger.json & output/ro-crate-metadata.json
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

from nichecompass_agent.adjudicator import (
    adjudicate_and_build_dossier,
    render_dossier_markdown,
)
from nichecompass_agent.clients.clinical_trials import search_terminated_trials_v2
from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.compliance.guardrails import assert_source_permitted
from nichecompass_agent.compliance.integrity_gate import run_integrity_gate
from nichecompass_agent.compliance.online_fdr import OnlineFDRLedger
from nichecompass_agent.compliance.provenance import write_ro_crate_metadata
from nichecompass_agent.figure_generator import render_mechanism_figure
from nichecompass_agent.hypothesis_synthesizer import (
    synthesize_hypothesis_portfolio,
    write_portfolio_artefacts,
)
from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.report_generator import render_html_report
from nichecompass_agent.research_swarm.verifier import verify_challenge, verify_claim
from nichecompass_agent.schemas import (
    AdversarialChallenge,
    AgentExecutionTrace,
    CircularityFlag,
    EvidenceClaim,
    HierarchicalDossier,
    OrthogonalEvaluationResult,
    PreRegisteredTestSpec,
    Severity,
    TargetHypothesisBlueprint,
    TargetHypothesisPortfolio,
    WeakEvidenceLink,
)


def resolve_agent_workspace_dir(
    agent_family: str,
    subdir: str = "output",
    run_id: str | None = None,
    repo_root: str | Path = ".",
) -> Path:
    """Resolve an isolated workspace path under ``gemini/`` or ``claude/``.

    Enforces agent workspace separation so Gemini/Antigravity runs and Claude
    runs never collide on shared directories.
    """
    normalised = agent_family.strip().lower()
    if normalised in {"gemini", "antigravity"}:
        root_name = "gemini"
    elif normalised == "claude":
        root_name = "claude"
    else:
        raise ValueError(
            f"Unsupported agent_family '{agent_family}'; expected 'gemini' or 'claude'."
        )
    base = Path(repo_root) / root_name / subdir
    return (base / run_id) if run_id else base


def build_tiered_hypothesis_portfolio(
    portfolio_id: str,
    dataset_label: str,
    fixture_paths: list[str | Path],
    dossier_paths: list[str | Path],
    output_dir: str | Path,
    blueprints_path: str | Path | None = None,
    stage1_additional_fixture_paths: list[str | Path] | None = None,
    fdr_ledger_path: str | Path | None = None,
    stage1_triage_path: str | Path | None = None,
    include_unmapped_dossiers: bool = True,
) -> tuple[TargetHypothesisPortfolio, dict[str, str]]:
    """Synthesise a non-filtering tiered target hypothesis portfolio (T1H1, T2H1, T3H1)."""
    fixtures = [load_fixture(p) for p in fixture_paths]
    stage1_extra = [load_fixture(p) for p in (stage1_additional_fixture_paths or [])]
    dossiers = [
        HierarchicalDossier.model_validate_json(Path(p).read_text(encoding="utf-8"))
        for p in dossier_paths
    ]

    blueprints: list[TargetHypothesisBlueprint] | None = None
    if blueprints_path is not None:
        raw_bps = json.loads(Path(blueprints_path).read_text(encoding="utf-8"))
        blueprints = [TargetHypothesisBlueprint.model_validate(item) for item in raw_bps]

    mechanism_svgs: dict[str, str] = {}
    for dp, dossier in zip(dossier_paths, dossiers, strict=False):
        svg_candidate = Path(dp).parent / "mechanism_figure.svg"
        if svg_candidate.exists():
            mechanism_svgs[dossier.quadruple.programme_name] = svg_candidate.read_text(
                encoding="utf-8"
            )

    fdr_data = (
        json.loads(Path(fdr_ledger_path).read_text(encoding="utf-8"))
        if fdr_ledger_path is not None and Path(fdr_ledger_path).exists()
        else None
    )
    triage_data = (
        json.loads(Path(stage1_triage_path).read_text(encoding="utf-8"))
        if stage1_triage_path is not None and Path(stage1_triage_path).exists()
        else None
    )

    portfolio = synthesize_hypothesis_portfolio(
        portfolio_id=portfolio_id,
        dataset_label=dataset_label,
        dossiers=dossiers,
        fixtures=fixtures,
        blueprints=blueprints,
        stage1_additional_fixtures=stage1_extra,
        include_unmapped_dossiers=include_unmapped_dossiers,
    )
    paths = write_portfolio_artefacts(
        portfolio=portfolio,
        output_dir=output_dir,
        mechanism_svgs=mechanism_svgs,
        fdr_ledger=fdr_data,
        stage1_triage=triage_data,
    )
    return portfolio, paths


def run_from_research_bundle(
    fixture_path: str | Path,
    bundle_path: str | Path,
    output_dir: str | Path = "output",
    run_live_integrity_checks: bool = False,
    fdr_ledger_path: str | Path | None = None,
    require_de_novo_addon_programme: bool = True,
    sealed_spec_path: str | Path | None = None,
) -> tuple[HierarchicalDossier, dict[str, str]]:
    """Deterministically verify, screen retractions, adjudicate, and render a bundle.

    ``require_de_novo_addon_programme`` is sealed into the specification digest,
    so waiving the de novo coverage floor is itself part of the pre-registered
    record rather than a silent change of mind after seeing a result.
    """
    nc_input = load_fixture(fixture_path)
    spec = compile_and_seal_spec(
        nc_input, require_de_novo_addon_programme=require_de_novo_addon_programme
    )
    if sealed_spec_path is not None:
        # The specification is compiled and sealed before any evidence is
        # gathered. created_utc is part of the digest, so recompiling here would
        # produce a different hash from the one that was pre-registered. Load
        # the sealed record instead, refuse it if it has been altered, and
        # refuse it if the fixture no longer compiles to the same mechanism.
        sealed = PreRegisteredTestSpec.model_validate_json(
            Path(sealed_spec_path).read_text(encoding="utf-8")
        )
        if not sealed.verify_hash():
            raise ValueError(f"Sealed specification {sealed_spec_path} fails its SHA-256 check")
        if sealed.quadruple != spec.quadruple:
            raise ValueError(
                f"Sealed specification {sealed_spec_path} no longer matches the fixture"
            )
        spec = sealed
    bundle: dict[str, Any] = json.loads(Path(bundle_path).read_text(encoding="utf-8"))

    lit_claims: list[EvidenceClaim] = []
    for idx, item in enumerate(bundle.get("literature_claims", []), start=1):
        assert_source_permitted(item.get("source_type", "pubmed"))
        claim = EvidenceClaim(
            claim_id=f"deep_lit_{idx:03d}",
            source_type=item.get("source_type", "pubmed"),
            source_id=item["source_id"],
            title=item.get("title", ""),
            claim_text=item["claim_text"],
            verbatim_quote=item["verbatim_quote"],
            source_passage=item["source_passage"],
            retrieval_depth=item.get("retrieval_depth", "abstract"),
            supports_mechanism=bool(item.get("supports_mechanism", True)),
            confidence=float(item.get("confidence", 0.85)),
            target_genes=list(item.get("target_genes", [])),
            target_cell_types=list(item.get("target_cell_types", [])),
        )
        lit_claims.append(verify_claim(claim))

    causal_claims: list[EvidenceClaim] = []
    for idx, item in enumerate(bundle.get("causal_claims", []), start=1):
        assert_source_permitted(item.get("source_type", "open_targets"))
        c_flag_raw = item.get("circularity_flag")
        c_flag = CircularityFlag(c_flag_raw) if c_flag_raw else None
        claim = EvidenceClaim(
            claim_id=f"deep_causal_{idx:03d}",
            source_type=item.get("source_type", "open_targets"),
            source_id=item["source_id"],
            title=item.get("title", ""),
            claim_text=item["claim_text"],
            verbatim_quote=item["verbatim_quote"],
            source_passage=item["source_passage"],
            retrieval_depth=item.get("retrieval_depth", "abstract"),
            circularity_flag=c_flag,
            supports_mechanism=bool(item.get("supports_mechanism", True)),
            confidence=float(item.get("confidence", 0.82)),
            target_genes=list(item.get("target_genes", [])),
            target_cell_types=list(item.get("target_cell_types", [])),
        )
        causal_claims.append(verify_claim(claim))

    orth_claims: list[EvidenceClaim] = []
    for idx, item in enumerate(bundle.get("orthogonal_claims", []), start=1):
        assert_source_permitted(item.get("source_type", "hpa"))
        claim = EvidenceClaim(
            claim_id=f"deep_orth_{idx:03d}",
            source_type=item.get("source_type", "hpa"),
            source_id=item["source_id"],
            title=item.get("title", ""),
            claim_text=item["claim_text"],
            verbatim_quote=item["verbatim_quote"],
            source_passage=item["source_passage"],
            retrieval_depth=item.get("retrieval_depth", "abstract"),
            supports_mechanism=bool(item.get("supports_mechanism", True)),
            confidence=float(item.get("confidence", 0.85)),
            target_genes=list(item.get("target_genes", [])),
            target_cell_types=list(item.get("target_cell_types", [])),
        )
        orth_claims.append(verify_claim(claim))

    adv_challenges: list[AdversarialChallenge] = []
    for idx, item in enumerate(bundle.get("adversarial_challenges", []), start=1):
        weak_links = [
            WeakEvidenceLink.model_validate(wl)
            for wl in item.get("targeted_weak_claims", [])
        ]
        ch = AdversarialChallenge(
            challenge_id=f"deep_adv_{idx:03d}",
            category=item["category"],
            description=item["description"],
            severity=Severity(item["severity"]),
            source_id=item["source_id"],
            verbatim_quote=item["verbatim_quote"],
            source_passage=item["source_passage"],
            suggested_revision=item.get("suggested_revision", ""),
            targeted_weak_claims=weak_links,
        )
        adv_challenges.append(verify_challenge(ch))

    agent_traces = [
        AgentExecutionTrace.model_validate(t)
        for t in bundle.get("agent_audit_trail", [])
    ]

    # Deterministic bibliographic integrity gate: retraction screen, preprint dedup, snippet block
    http_client = CachedAsyncHTTPClient(offline_mode=not run_live_integrity_checks)
    try:
        lit_claims, lit_integrity = asyncio.run(run_integrity_gate(lit_claims, http_client))
        orth_claims, orth_integrity = asyncio.run(run_integrity_gate(orth_claims, http_client))
        if run_live_integrity_checks:
            ct_hits = asyncio.run(
                search_terminated_trials_v2(
                    target_terms=spec.quadruple.mediating_ligands + spec.quadruple.mediating_receptors,
                    condition="breast cancer" if "breast" in spec.quadruple.disease_label.lower() else spec.quadruple.disease_label,
                    http_client=http_client,
                    page_size=4,
                )
            )
            adv_challenges.extend(ct_hits)
    finally:
        http_client.close()

    integrity_audit = {
        "literature_gate": lit_integrity,
        "orthogonal_gate": orth_integrity,
        "clinicaltrials_v2_live_checked": run_live_integrity_checks,
    }

    orthogonal_result = OrthogonalEvaluationResult(
        programme_name=spec.quadruple.programme_name,
        evaluated_genes=spec.quadruple.all_programme_genes,
        de_novo_genes_evaluated=spec.quadruple.downstream_de_novo_targets,
        protein_asymmetric_boost=bool(bundle.get("protein_asymmetric_boost", True)),
        protein_absence_caveat=bundle.get(
            "protein_corroboration_summary",
            "Secreted paracrine ligands are retained without veto under asymmetric protein weighting.",
        ),
        orthogonal_claims=orth_claims,
        overall_programme_corroborated=any(c.verified_substring for c in orth_claims),
    )

    dossier = adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=lit_claims,
        causal_claims=causal_claims,
        orthogonal_result=orthogonal_result,
        adversarial_challenges=adv_challenges,
        revision_count=0,
    )

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    dossier_json_path = out_dir / "dossier.json"
    dossier_md_path = out_dir / "dossier.md"
    svg_path = out_dir / "mechanism_figure.svg"
    png_path = out_dir / "mechanism_figure.png"
    html_path = out_dir / "report.html"
    fdr_path = Path(fdr_ledger_path) if fdr_ledger_path is not None else (out_dir / "online_fdr_ledger.json")

    dossier_json_path.write_text(dossier.model_dump_json(indent=2), encoding="utf-8")
    dossier_md_path.write_text(render_dossier_markdown(dossier), encoding="utf-8")
    render_mechanism_figure(
        dossier=dossier,
        nc_input=nc_input,
        svg_path=svg_path,
        png_path=png_path,
        dpi=300,
    )
    render_html_report(
        dossier=dossier,
        svg_path=svg_path,
        html_path=html_path,
        offline_mode=False,
        synthesis_engine_override=str(bundle.get("synthesis_engine", "Parallel research subagents + Deterministic Verifier")),
    )

    ledger = OnlineFDRLedger(fdr_path)
    ledger.record_test(
        spec_sha256=dossier.pre_registration_sha256,
        programme_name=dossier.quadruple.programme_name,
        empirical_p_value=nc_input.aggregate_statistics.programme_niche_enrichment.receiver_intrinsic_empirical_p,
        revision_number=dossier.revision_count,
    )

    paths = {
        "dossier_json": str(dossier_json_path),
        "dossier_md": str(dossier_md_path),
        "figure_svg": str(svg_path),
        "figure_png": str(png_path),
        "report_html": str(html_path),
        "online_fdr_ledger": str(fdr_path),
    }
    if agent_traces:
        audit_path = out_dir / "agent_audit_trail.json"
        audit_path.write_text(
            json.dumps([t.model_dump(mode="json") for t in agent_traces], indent=2),
            encoding="utf-8",
        )
        paths["agent_audit_trail"] = str(audit_path)
    integrity_path = out_dir / "integrity_audit.json"
    integrity_path.write_text(json.dumps(integrity_audit, indent=2), encoding="utf-8")
    paths["integrity_audit"] = str(integrity_path)
    ro_crate_path = write_ro_crate_metadata(
        output_dir=out_dir,
        fixture_path=fixture_path,
        pre_registration_sha256=dossier.pre_registration_sha256,
        artefact_paths=paths,
        verdict=dossier.overall_verdict.value,
        revision_count=dossier.revision_count,
    )
    paths["ro_crate_metadata"] = str(ro_crate_path)
    return dossier, paths
