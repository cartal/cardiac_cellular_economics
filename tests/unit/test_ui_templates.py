"""Unit tests verifying byte-for-byte reproducibility of the inline SVG DAG UI template."""

from __future__ import annotations

import hashlib

from nichecompass_agent.ui_templates import (
    PipelineLiveStatus,
    PipelineNodeState,
    render_live_pipeline_dag_html,
)


def test_live_pipeline_dag_html_is_deterministic_and_uses_canonical_svg() -> None:
    payload = PipelineLiveStatus(
        programme_label="SPP1_combined_GP",
        current_stage=2,
        stage_subtitle="Stage 2 (Phase A): Running 3 isolated Gemini research subagents...",
        batch_summary="PROMOTE: 0 | REVISE: 20 | REJECT: 5",
        nodes=[
            PipelineNodeState(node_id="ingest", status="done", metric="14 genes (6 de novo)"),
            PipelineNodeState(node_id="seal", status="done", metric="89089fd351b2..."),
            PipelineNodeState(node_id="lit", status="running", metric="Searching full-text XML..."),
        ],
    )

    html_a = render_live_pipeline_dag_html(payload)
    html_b = render_live_pipeline_dag_html(payload)

    assert hashlib.sha256(html_a.encode("utf-8")).hexdigest() == hashlib.sha256(
        html_b.encode("utf-8")
    ).hexdigest()
    assert '<svg id="dag-svg" viewBox="0 0 1060 310"' in html_a
    assert "bg-transparent" in html_a
    assert "Phase A (Parallel)" in html_a
    assert "Phase B (Audit)" in html_a
    assert "PROMOTE: 0 | REVISE: 20 | REJECT: 5" in html_a
