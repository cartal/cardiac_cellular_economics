"""LangGraph state machine orchestrator with persistent SQLite checkpointing.

Wires ingestion, mechanism compilation, SHA-256 pre-registration sealing, the
parallel multi-agentic research swarm, orthogonal programme-as-unit evaluation,
rule-bound adjudication (with REVISE loop capped at two cycles), and
BioRender-style figure generation into an auditable state graph.
"""

from __future__ import annotations

import asyncio
import sqlite3
from pathlib import Path
from typing import Any, TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph

from nichecompass_agent.adjudicator import (
    adjudicate_and_build_dossier,
    render_dossier_markdown,
)
from nichecompass_agent.clients.http_cache import CachedAsyncHTTPClient
from nichecompass_agent.compliance.online_fdr import OnlineFDRLedger
from nichecompass_agent.compliance.provenance import write_ro_crate_metadata
from nichecompass_agent.figure_generator import render_mechanism_figure
from nichecompass_agent.ingestion import ingest_nichecompass_input
from nichecompass_agent.mechanism_compiler import compile_and_seal_spec
from nichecompass_agent.orthogonal_evaluator import run_orthogonal_evaluator
from nichecompass_agent.report_generator import render_html_report
from nichecompass_agent.research_swarm.adversary_agent import run_adversary_agent
from nichecompass_agent.research_swarm.causal_agent import run_causal_agent
from nichecompass_agent.research_swarm.literature_agent import run_literature_agent
from nichecompass_agent.schemas import (
    AdversarialChallenge,
    EvidenceClaim,
    HierarchicalDossier,
    NicheCompassInput,
    OrthogonalEvaluationResult,
    PreRegisteredTestSpec,
    Verdict,
)


class WorkflowState(TypedDict, total=False):
    fixture_path: str
    output_dir: str
    offline_mode: bool
    nc_input: dict[str, Any]
    spec: dict[str, Any]
    literature_claims: list[dict[str, Any]]
    causal_claims: list[dict[str, Any]]
    adversarial_challenges: list[dict[str, Any]]
    orthogonal_result: dict[str, Any]
    dossier: dict[str, Any]
    revision_count: int
    revision_notes: str
    output_paths: dict[str, str]


def _build_graph(http_client: CachedAsyncHTTPClient) -> StateGraph[WorkflowState]:
    """Construct the LangGraph workflow state machine."""

    def ingest_node(state: WorkflowState) -> dict[str, Any]:
        nc_input = asyncio.run(
            ingest_nichecompass_input(state["fixture_path"], http_client=http_client)
        )
        return {
            "nc_input": nc_input.model_dump(mode="json"),
            "revision_count": state.get("revision_count", 0),
            "revision_notes": state.get("revision_notes", ""),
        }

    def compile_spec_node(state: WorkflowState) -> dict[str, Any]:
        nc_input = NicheCompassInput.model_validate(state["nc_input"])
        rev = state.get("revision_count", 0)
        notes = state.get("revision_notes", "")
        spec = compile_and_seal_spec(
            nc_input=nc_input,
            programme_index=0,
            revision_number=rev,
            revision_notes=notes,
            enforce_tier2_depth_floors=not bool(state.get("offline_mode", False)),
        )
        return {"spec": spec.model_dump(mode="json")}

    def research_swarm_node(state: WorkflowState) -> dict[str, Any]:
        nc_input = NicheCompassInput.model_validate(state["nc_input"])
        spec = PreRegisteredTestSpec.model_validate(state["spec"])
        programme = nc_input.gene_programmes[0]

        async def _run_parallel() -> tuple[
            list[EvidenceClaim], list[EvidenceClaim], list[AdversarialChallenge]
        ]:
            return await asyncio.gather(
                run_literature_agent(spec.quadruple, http_client),
                run_causal_agent(spec.quadruple, programme, http_client),
                run_adversary_agent(spec.quadruple, nc_input.cellular_composition, http_client),
            )

        lit_claims, causal_claims, adv_challenges = asyncio.run(_run_parallel())
        return {
            "literature_claims": [c.model_dump(mode="json") for c in lit_claims],
            "causal_claims": [c.model_dump(mode="json") for c in causal_claims],
            "adversarial_challenges": [ch.model_dump(mode="json") for ch in adv_challenges],
        }

    def orthogonal_eval_node(state: WorkflowState) -> dict[str, Any]:
        nc_input = NicheCompassInput.model_validate(state["nc_input"])
        spec = PreRegisteredTestSpec.model_validate(state["spec"])
        programme = nc_input.gene_programmes[0]
        gene_to_ensembl = {
            g.symbol: g.ensembl_id
            for g in (programme.prior_masked_genes + programme.de_novo_addon_genes)
        }
        result = asyncio.run(
            run_orthogonal_evaluator(
                spec.quadruple,
                http_client,
                gene_to_ensembl=gene_to_ensembl,
            )
        )
        return {"orthogonal_result": result.model_dump(mode="json")}

    def adjudicate_node(state: WorkflowState) -> dict[str, Any]:
        nc_input = NicheCompassInput.model_validate(state["nc_input"])
        spec = PreRegisteredTestSpec.model_validate(state["spec"])
        lit_claims = [EvidenceClaim.model_validate(x) for x in state["literature_claims"]]
        causal_claims = [EvidenceClaim.model_validate(x) for x in state["causal_claims"]]
        adv_challenges = [
            AdversarialChallenge.model_validate(x) for x in state["adversarial_challenges"]
        ]
        orth = OrthogonalEvaluationResult.model_validate(state["orthogonal_result"])
        rev = state.get("revision_count", 0)

        dossier = adjudicate_and_build_dossier(
            nc_input=nc_input,
            spec=spec,
            literature_claims=lit_claims,
            causal_claims=causal_claims,
            orthogonal_result=orth,
            adversarial_challenges=adv_challenges,
            revision_count=rev,
        )

        next_rev = rev + 1 if dossier.overall_verdict == Verdict.REVISE else rev
        return {
            "dossier": dossier.model_dump(mode="json"),
            "revision_count": next_rev,
            "revision_notes": dossier.overall_reason if dossier.overall_verdict == Verdict.REVISE else "",
        }

    def route_after_adjudication(state: WorkflowState) -> str:
        dossier = HierarchicalDossier.model_validate(state["dossier"])
        spec = PreRegisteredTestSpec.model_validate(state["spec"])
        if (
            dossier.overall_verdict == Verdict.REVISE
            and state.get("revision_count", 0) <= spec.max_revision_cycles
        ):
            return "compile_spec"
        return "render_outputs"

    def render_outputs_node(state: WorkflowState) -> dict[str, Any]:
        out_dir = Path(state["output_dir"])
        out_dir.mkdir(parents=True, exist_ok=True)

        nc_input = NicheCompassInput.model_validate(state["nc_input"])
        dossier = HierarchicalDossier.model_validate(state["dossier"])

        dossier_json_path = out_dir / "dossier.json"
        dossier_md_path = out_dir / "dossier.md"
        svg_path = out_dir / "mechanism_figure.svg"
        png_path = out_dir / "mechanism_figure.png"
        html_path = out_dir / "report.html"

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
            offline_mode=bool(state.get("offline_mode", False)),
        )

        # Stage 3: Online-FDR alpha-wealth ledger + Workflow Run RO-Crate 1.3 provenance
        fdr_path = out_dir / "online_fdr_ledger.json"
        ledger = OnlineFDRLedger(fdr_path)
        ledger.record_test(
            spec_sha256=dossier.pre_registration_sha256,
            programme_name=dossier.quadruple.programme_name,
            empirical_p_value=nc_input.aggregate_statistics.programme_niche_enrichment.receiver_intrinsic_empirical_p,
            revision_number=dossier.revision_count,
        )

        artefact_paths = {
            "dossier_json": str(dossier_json_path),
            "dossier_md": str(dossier_md_path),
            "figure_svg": str(svg_path),
            "figure_png": str(png_path),
            "report_html": str(html_path),
            "online_fdr_ledger": str(fdr_path),
        }
        ro_crate_path = write_ro_crate_metadata(
            output_dir=out_dir,
            fixture_path=state["fixture_path"],
            pre_registration_sha256=dossier.pre_registration_sha256,
            artefact_paths=artefact_paths,
            verdict=dossier.overall_verdict.value,
            revision_count=dossier.revision_count,
        )
        artefact_paths["ro_crate_metadata"] = str(ro_crate_path)

        return {"output_paths": artefact_paths}

    graph: StateGraph[WorkflowState] = StateGraph(WorkflowState)
    graph.add_node("ingest", ingest_node)
    graph.add_node("compile_spec", compile_spec_node)
    graph.add_node("research_swarm", research_swarm_node)
    graph.add_node("orthogonal_eval", orthogonal_eval_node)
    graph.add_node("adjudicate", adjudicate_node)
    graph.add_node("render_outputs", render_outputs_node)

    graph.add_edge(START, "ingest")
    graph.add_edge("ingest", "compile_spec")
    graph.add_edge("compile_spec", "research_swarm")
    graph.add_edge("research_swarm", "orthogonal_eval")
    graph.add_edge("orthogonal_eval", "adjudicate")
    graph.add_conditional_edges(
        "adjudicate",
        route_after_adjudication,
        {"compile_spec": "compile_spec", "render_outputs": "render_outputs"},
    )
    graph.add_edge("render_outputs", END)
    return graph


def run_workflow(
    fixture_path: str | Path = "data/toy_nichecompass_fixture.json",
    output_dir: str | Path = "output",
    checkpoint_db: str | Path = ".checkpoints/langgraph_checkpoints.sqlite",
    cache_dir: str | Path = ".api_cache",
    offline_mode: bool = True,
    thread_id: str = "nichecompass_default_run",
) -> tuple[HierarchicalDossier, dict[str, str]]:
    """Execute the complete LangGraph workflow with persistent SQLite checkpointing."""
    cp_path = Path(checkpoint_db)
    cp_path.parent.mkdir(parents=True, exist_ok=True)

    http_client = CachedAsyncHTTPClient(cache_dir=cache_dir, offline_mode=offline_mode)
    conn = sqlite3.connect(str(cp_path), check_same_thread=False)
    try:
        checkpointer = SqliteSaver(conn)
        app = _build_graph(http_client).compile(checkpointer=checkpointer)
        final_state = app.invoke(
            {
                "fixture_path": str(fixture_path),
                "output_dir": str(output_dir),
                "offline_mode": offline_mode,
            },
            config={"configurable": {"thread_id": thread_id}},
        )
        dossier = HierarchicalDossier.model_validate(final_state["dossier"])
        return dossier, dict(final_state["output_paths"])
    finally:
        conn.close()
        http_client.close()
