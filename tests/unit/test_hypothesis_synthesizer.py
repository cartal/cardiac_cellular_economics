"""Unit tests for non-filtering tiered Target Hypothesis Synthesis (T1H1, T2H1, T3H1)."""

from __future__ import annotations

from pathlib import Path

import pytest

from nichecompass_agent.adjudicator import adjudicate_and_build_dossier
from nichecompass_agent.hypothesis_synthesizer import (
    render_portfolio_explorer_html,
    render_portfolio_markdown,
    synthesize_hypothesis_portfolio,
    write_portfolio_artefacts,
)
from nichecompass_agent.ingestion import load_fixture
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.orthogonal_evaluator import _offline_orthogonal_result
from nichecompass_agent.research_swarm.causal_agent import _offline_causal_claims
from nichecompass_agent.research_swarm.verifier import verify_challenge, verify_claim
from nichecompass_agent.schemas import (
    AdversarialChallenge,
    EvidenceClaim,
    HypothesisSpot,
    HypothesisTier,
    Severity,
    SpotPolarity,
    TargetHypothesisBlueprint,
    Verdict,
)
from nichecompass_agent.skill_runner import resolve_agent_workspace_dir

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "data" / "toy_nichecompass_fixture.json"


def _make_lit(idx: int, genes: list[str], depth: str = "full_text_xml") -> EvidenceClaim:
    passage = f"Primary study {idx} linking {', '.join(genes)} to fibrotic stromal remodelling."
    return verify_claim(
        EvidenceClaim(
            claim_id=f"lit_{idx:03d}",
            source_type="pubmed",
            source_id=f"PMID:410000{idx:02d}",
            title=f"Study {idx}",
            claim_text=f"Mechanistic evidence for {', '.join(genes)} in disease progression.",
            verbatim_quote=f"Primary study {idx} linking {', '.join(genes)}",
            source_passage=passage,
            retrieval_depth=depth,
            supports_mechanism=True,
            target_genes=genes,
        )
    )


def _make_challenge(
    idx: int,
    category: str,
    severity: Severity,
    description: str,
    suggested_revision: str = "Run targeted perturbation validation.",
) -> AdversarialChallenge:
    passage = f"Audit evidence {idx}: {description}"
    return verify_challenge(
        AdversarialChallenge(
            challenge_id=f"adv_{idx:03d}",
            category=category,
            description=description,
            severity=severity,
            source_id=f"PMID:510000{idx:02d}",
            verbatim_quote=f"Audit evidence {idx}:",
            source_passage=passage,
            suggested_revision=suggested_revision,
        )
    )


def test_rejected_dossier_is_not_filtered_out_and_grounds_community_cells() -> None:
    nc_input = load_fixture(FIXTURE_PATH)
    spec = compile_and_seal_spec(nc_input, enforce_tier2_depth_floors=True)
    causal = _offline_causal_claims(spec.quadruple, nc_input.gene_programmes[0].prior_gene_symbols)
    orth = _offline_orthogonal_result(spec.quadruple)

    lit = [
        _make_lit(1, ["POSTN", "CTHRC1"]),
        _make_lit(2, ["THBS2"]),
        _make_lit(3, ["INHBA"]),
        _make_lit(4, ["COL11A1"]),
        _make_lit(5, ["SFRP4"]),
        _make_lit(6, ["SPP1", "CD44"]),
    ]
    # A novelty-only clinical trial challenge plus a toxicity challenge triggers REJECT in legacy adjudicator
    adv = [
        _make_challenge(
            1,
            "clinical_safety_efficacy",
            Severity.CRITICAL,
            "No clinical trial has tested POSTN blockade in human breast carcinoma yet.",
            "Initiate preclinical PD validation before Phase I design.",
        ),
        _make_challenge(
            2,
            "competing_ligands",
            Severity.MAJOR,
            "Fibronectin competes with SPP1 at CD44/integrin sites.",
            "Test competitive ligand displacement in co-culture.",
        ),
        _make_challenge(3, "cellular_attribution", Severity.MINOR, "Minor fibroblast subtype overlap."),
        _make_challenge(4, "spatial_functional_contradiction", Severity.MINOR, "Stage-dependent stroma."),
    ]
    dossier = adjudicate_and_build_dossier(
        nc_input=nc_input,
        spec=spec,
        literature_claims=lit,
        causal_claims=causal,
        orthogonal_result=orth,
        adversarial_challenges=adv,
        revision_count=0,
    )
    assert dossier.overall_verdict == Verdict.REJECT

    # Tiered synthesiser MUST NOT filter it out; novelty-only trial challenge is calibrated as MAJOR_RISK -> T1H1
    portfolio = synthesize_hypothesis_portfolio(
        portfolio_id="toy_tiered_portfolio",
        dataset_label="Human Invasive Breast Carcinoma Toy Test",
        dossiers=[dossier],
        fixtures=[nc_input],
    )
    assert portfolio.total_hypotheses_synthesised == 1
    assert portfolio.tier_counts == {"T1": 1, "T2": 0, "T3": 0}
    hyp = portfolio.hypotheses[0]
    assert hyp.hypothesis_id == "T1H1"
    assert hyp.tier == HypothesisTier.T1
    assert len(hyp.strong_spots) >= 2
    assert len(hyp.weak_spots) >= 2

    # Community & resident cell grounding must be populated
    assert len(hyp.community_contexts) == 1
    comm = hyp.community_contexts[0]
    assert comm.niche_name == nc_input.niche_metadata.niche_name
    roles = {c.mechanistic_role for c in comm.involved_cells}
    assert "Primary Sender" in roles
    assert "Primary Receiver" in roles
    assert len(portfolio.community_inventory) == 1
    assert "T1H1" in portfolio.community_inventory[0]["hypothesis_ids"]


def test_multi_programme_blueprint_and_sequential_tier_ids(tmp_path: Path) -> None:
    fx1 = load_fixture(FIXTURE_PATH)
    # Build a second distinct programme fixture in the same dataset
    fx2 = fx1.model_copy(deep=True)
    fx2.fixture_metadata.fixture_id = "toy_second_gp"
    fx2.gene_programmes[0].programme_name = "POSTN_ECM_remodelling_GP"

    spec1 = compile_and_seal_spec(fx1, enforce_tier2_depth_floors=False)
    spec2 = compile_and_seal_spec(fx2, enforce_tier2_depth_floors=False)

    d1 = adjudicate_and_build_dossier(
        nc_input=fx1,
        spec=spec1,
        literature_claims=[_make_lit(1, ["POSTN", "SPP1"]), _make_lit(2, ["CTHRC1"])],
        causal_claims=_offline_causal_claims(spec1.quadruple, fx1.gene_programmes[0].prior_gene_symbols),
        orthogonal_result=_offline_orthogonal_result(spec1.quadruple),
        adversarial_challenges=[
            _make_challenge(1, "clinical_safety_efficacy", Severity.MINOR, "Novel target; no prior human trials.")
        ],
    )
    d2 = adjudicate_and_build_dossier(
        nc_input=fx2,
        spec=spec2,
        literature_claims=[_make_lit(3, ["POSTN", "INHBA"]), _make_lit(4, ["COL11A1"])],
        causal_claims=_offline_causal_claims(spec2.quadruple, fx2.gene_programmes[0].prior_gene_symbols),
        orthogonal_result=_offline_orthogonal_result(spec2.quadruple),
        adversarial_challenges=[
            _make_challenge(
                2,
                "clinical_safety_efficacy",
                Severity.CRITICAL,
                "Documented grade 3 hypertension and vascular aneurysm toxicity in systemic blockade.",
            )
        ],
    )

    blueprints = [
        TargetHypothesisBlueprint(
            title="Convergent POSTN/CTHRC1 stromal blockade across two programmes",
            target_genes=["POSTN", "CTHRC1"],
            proposed_modality_direction="Targeted antibody antagonism",
            source_programme_names=[
                fx1.gene_programmes[0].programme_name,
                fx2.gene_programmes[0].programme_name,
            ],
            mechanistic_summary="Multi-programme convergence on myofibroblast POSTN/CTHRC1 remodelling.",
            preferred_tier=HypothesisTier.T1,
            involved_sender_cells=[fx1.gene_programmes[0].candidate_sender_cell_type],
            involved_receiver_cells=[fx1.gene_programmes[0].candidate_receiver_cell_type],
            extra_strong_spots=[
                HypothesisSpot(
                    pillar="literature_biology",
                    polarity=SpotPolarity.STRONG_SPOT,
                    strength_or_risk_level="HIGH",
                    summary="Convergent multi-programme support for POSTN/CTHRC1.",
                    source_ids=["PMID:41000001", "PMID:41000003"],
                    verified=True,
                )
            ],
        ),
        TargetHypothesisBlueprint(
            title="Single-programme SPP1/CD44 conditional axis",
            target_genes=["SPP1", "CD44"],
            proposed_modality_direction="Ligand-receptor blockade",
            source_programme_names=[fx1.gene_programmes[0].programme_name],
            mechanistic_summary="Single-programme hypothesis with conditional delivery considerations.",
            preferred_tier=HypothesisTier.T2,
        ),
        TargetHypothesisBlueprint(
            title="Exploratory high-risk systemic vascular blockade",
            target_genes=["INHBA"],
            proposed_modality_direction="Exploratory watch-list",
            source_programme_names=[fx2.gene_programmes[0].programme_name],
            mechanistic_summary="Retained in Tier 3 with explicit vascular safety weak spots.",
            preferred_tier=HypothesisTier.T3,
        ),
    ]

    portfolio = synthesize_hypothesis_portfolio(
        portfolio_id="multi_gp_test",
        dataset_label="Multi-GP Convergence Test",
        dossiers=[d1, d2],
        fixtures=[fx1, fx2],
        blueprints=blueprints,
        include_unmapped_dossiers=True,
    )

    assert portfolio.total_programmes_analysed == 2
    assert portfolio.total_hypotheses_synthesised == 3
    assert portfolio.tier_counts == {"T1": 1, "T2": 1, "T3": 1}
    ids = [h.hypothesis_id for h in portfolio.hypotheses]
    assert ids == ["T1H1", "T2H1", "T3H1"]
    assert len(portfolio.hypotheses[0].source_programme_names) == 2

    md = render_portfolio_markdown(portfolio)
    assert "T1H1" in md and "T2H1" in md and "T3H1" in md
    assert "—" not in md
    assert "kill" not in md.lower()

    html_doc = render_portfolio_explorer_html(portfolio)
    assert "T1H1" in html_doc
    assert "Non-Filtering Evidence Synthesis" in html_doc

    written = write_portfolio_artefacts(portfolio, tmp_path)
    for p in written.values():
        assert Path(p).exists()


def test_resolve_agent_workspace_dir_enforces_claude_and_gemini_isolation(tmp_path: Path) -> None:
    g_path = resolve_agent_workspace_dir("gemini", "output", "sci_run", repo_root=tmp_path)
    a_path = resolve_agent_workspace_dir("antigravity", "data", "sci_run", repo_root=tmp_path)
    c_path = resolve_agent_workspace_dir("claude", "output", "sci_run", repo_root=tmp_path)

    assert g_path == tmp_path / "gemini" / "output" / "sci_run"
    assert a_path == tmp_path / "gemini" / "data" / "sci_run"
    assert c_path == tmp_path / "claude" / "output" / "sci_run"

    with pytest.raises(ValueError, match="Unsupported agent_family"):
        resolve_agent_workspace_dir("other_model", repo_root=tmp_path)
