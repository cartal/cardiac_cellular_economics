"""Deterministic, version-controlled HTML UI templates for Antigravity artifacts.

Guarantees 100% reproducible visual layouts across chats and runs: agents must
never hand-author ad-hoc HTML/CSS for the live pipeline visualiser. Instead,
they pass structured state to render_live_pipeline_dag_html() and write the
returned HTML verbatim to the Antigravity artifact directory.
"""

from __future__ import annotations

import html
import json
from typing import Literal

from pydantic import BaseModel, Field

from .theme import FONT_MONO, FONT_STACK

NodeStatus = Literal["pending", "running", "done", "flagged"]


class PipelineNodeState(BaseModel):
    """State of a single node in the canonical 12-node Tier 2 workflow DAG."""

    node_id: str
    status: NodeStatus = "pending"
    metric: str = "Queued"


class PipelineLiveStatus(BaseModel):
    """Canonical typed payload for the reproducible inline 5-stage SVG DAG."""

    programme_label: str
    current_stage: int = Field(ge=1, le=5, default=1)
    stage_subtitle: str
    batch_summary: str = ""
    nodes: list[PipelineNodeState] = Field(default_factory=list)


CANONICAL_NODES: list[dict[str, object]] = [
    {"id": "ingest", "stage": 1, "x": 10, "y": 76, "w": 155, "h": 62, "title": "1. Fixture & OLS4"},
    {"id": "seal", "stage": 1, "x": 10, "y": 168, "w": 155, "h": 62, "title": "SHA-256 Seal"},
    {"id": "lit", "stage": 2, "x": 210, "y": 26, "w": 190, "h": 66, "title": "2a. Literature Agent"},
    {"id": "causal", "stage": 2, "x": 210, "y": 120, "w": 190, "h": 66, "title": "2b. Causal & Targets"},
    {"id": "orth", "stage": 2, "x": 210, "y": 214, "w": 190, "h": 66, "title": "2c. Orthogonal Atlas"},
    {"id": "adv", "stage": 3, "x": 450, "y": 66, "w": 190, "h": 72, "title": "3a. Adversarial Audit"},
    {"id": "ctgov", "stage": 3, "x": 450, "y": 168, "w": 190, "h": 72, "title": "3b. ClinicalTrials v2"},
    {"id": "verify", "stage": 4, "x": 690, "y": 20, "w": 165, "h": 56, "title": "4a. Verifier Gate"},
    {"id": "retract", "stage": 4, "x": 690, "y": 92, "w": 165, "h": 56, "title": "4b. Retraction Gate"},
    {"id": "adj", "stage": 4, "x": 690, "y": 164, "w": 165, "h": 56, "title": "4c. Tier Synthesiser"},
    {"id": "crate", "stage": 4, "x": 690, "y": 236, "w": 165, "h": 56, "title": "4d. RO-Crate 1.3"},
    {"id": "viz", "stage": 5, "x": 900, "y": 106, "w": 150, "h": 96, "title": "5. Explorer"},
]

CANONICAL_EDGES: list[tuple[str, str]] = [
    ("ingest", "seal"),
    ("ingest", "lit"),
    ("ingest", "causal"),
    ("ingest", "orth"),
    ("lit", "adv"),
    ("causal", "adv"),
    ("orth", "adv"),
    ("causal", "ctgov"),
    ("adv", "verify"),
    ("ctgov", "verify"),
    ("lit", "verify"),
    ("orth", "verify"),
    ("verify", "retract"),
    ("retract", "adj"),
    ("adj", "crate"),
    ("adj", "viz"),
    ("crate", "viz"),
]


def _esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def render_live_pipeline_dag_html(status: PipelineLiveStatus) -> str:
    """Render the canonical, reproducible 5-stage inline SVG DAG widget.

    Sized strictly <= 420px tall with bg-transparent for immediate inline
    embedding in Antigravity chat via <agent-embed>.
    """
    overrides = {n.node_id: n for n in status.nodes}
    resolved_nodes: list[dict[str, object]] = []
    done_count = 0

    for base in CANONICAL_NODES:
        nid = str(base["id"])
        n_stage = int(str(base["stage"]))
        ov = overrides.get(nid)
        if ov is not None:
            st = ov.status
            metric = ov.metric
        elif status.current_stage > n_stage:
            st = "done"
            metric = "Complete"
        elif status.current_stage == n_stage:
            st = "done" if n_stage == 5 else "running"
            metric = "Complete" if n_stage == 5 else "Running..."
        else:
            st = "pending"
            metric = "Queued"

        if st in {"done", "flagged"}:
            done_count += 1
        resolved_nodes.append({**base, "status": st, "metric": metric})

    nodes_json = json.dumps(resolved_nodes).replace("</", "<\\/")
    edges_json = json.dumps(CANONICAL_EDGES)
    is_complete = status.current_stage >= 5 and done_count == len(CANONICAL_NODES)
    badge_text = "5 / 5 Complete" if is_complete else f"Stage {status.current_stage} / 5 Running"
    badge_cls = (
        "border-[var(--success)] text-[var(--success)]"
        if is_complete
        else "border-[var(--primary)] text-[var(--primary)]"
    )
    batch_pill = (
        f'<span class="font-mono text-[var(--muted-foreground)]">{_esc(status.batch_summary)}</span>'
        if status.batch_summary
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    @keyframes pulseRing {{
      0%, 100% {{ stroke-opacity: 0.95; stroke-width: 2.8; }}
      50% {{ stroke-opacity: 0.35; stroke-width: 5.5; }}
    }}
    .node-running {{ animation: pulseRing 1.4s ease-in-out infinite; }}
  </style>
</head>
<body class="bg-transparent text-[var(--foreground)] antialiased p-0 m-0">
  <div class="py-2 space-y-2.5 min-w-0">
    <div class="flex flex-wrap items-center justify-between gap-x-4 gap-y-1.5 pb-2 border-b border-[var(--card-border)] text-xs">
      <div class="flex items-center gap-2 min-w-0">
        <span class="font-bold truncate">{_esc(status.programme_label)}</span>
        <span class="px-2 py-0.5 rounded-full font-semibold border {badge_cls}">{_esc(badge_text)}</span>
      </div>
      <div class="flex items-center gap-3">
        {batch_pill}
        <span class="font-mono tabular-nums text-[var(--muted-foreground)]">{done_count}/{len(CANONICAL_NODES)} nodes</span>
      </div>
    </div>

    <div class="w-full overflow-x-auto">
      <svg id="dag-svg" viewBox="0 0 1060 310" class="w-full h-auto min-w-[680px] block"></svg>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-2 pt-1.5 border-t border-[var(--card-border)] text-xs text-[var(--muted-foreground)]">
      <span class="truncate">{_esc(status.stage_subtitle)}</span>
      <div class="flex items-center gap-3 shrink-0">
        <span class="inline-flex items-center gap-1"><span class="w-2 h-2 rounded-full inline-block" style="background:#33454F"></span>Done</span>
        <span class="inline-flex items-center gap-1"><span class="w-2 h-2 rounded-full inline-block" style="background:#33454F"></span>Running</span>
        <span class="inline-flex items-center gap-1"><span class="w-2 h-2 rounded-full inline-block" style="background:#9C5244"></span>Critical</span>
        <span class="inline-flex items-center gap-1"><span class="w-2 h-2 rounded-full inline-block" style="background:#78909C"></span>Pending</span>
      </div>
    </div>
  </div>

  <script>
    const NODES = {nodes_json};
    const EDGES = {edges_json};
    const CURRENT_STAGE = {status.current_stage};
    const map = Object.fromEntries(NODES.map(n => [n.id, n]));
    const svg = document.getElementById("dag-svg");

    let out = `
      <defs>
        <marker id="a" markerWidth="7" markerHeight="5" refX="6" refY="2.5" orient="auto">
          <path d="M0,0 L7,2.5 L0,5 Z" fill="currentColor" fill-opacity="0.45"/>
        </marker>
      </defs>
      <rect x="200" y="8" width="210" height="288" rx="10" fill="currentColor" fill-opacity="0.03" stroke="currentColor" stroke-opacity="0.14" stroke-dasharray="4,3"/>
      <text x="305" y="21" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor" fill-opacity="0.65">Phase A (Parallel)</text>
      <rect x="440" y="42" width="210" height="218" rx="10" fill="currentColor" fill-opacity="0.03" stroke="currentColor" stroke-opacity="0.14" stroke-dasharray="4,3"/>
      <text x="545" y="57" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor" fill-opacity="0.65">Phase B (Audit)</text>
    `;

    EDGES.forEach(([s, d]) => {{
      const a = map[s], b = map[d];
      const active = CURRENT_STAGE >= b.stage;
      if (a.x === b.x) {{
        out += `<line x1="${{a.x + a.w/2}}" y1="${{a.y + a.h}}" x2="${{b.x + b.w/2}}" y2="${{b.y}}" stroke="currentColor" stroke-opacity="${{active ? 0.5 : 0.14}}" stroke-width="1.6" marker-end="url(#a)"/>`;
      }} else {{
        const x1 = a.x + a.w, y1 = a.y + a.h/2, x2 = b.x, y2 = b.y + b.h/2, mx = (x1 + x2)/2;
        out += `<path d="M${{x1}},${{y1}} C${{mx}},${{y1}} ${{mx}},${{y2}} ${{x2}},${{y2}}" fill="none" stroke="currentColor" stroke-opacity="${{active ? 0.48 : 0.14}}" stroke-width="${{active ? 1.8 : 1.2}}" marker-end="url(#a)"/>`;
      }}
    }});

    NODES.forEach(n => {{
      const st = n.status;
      const col = st === "done" ? "#33454F" : st === "running" ? "#33454F" : st === "flagged" ? "#9C5244" : "#78909C";
      out += `
        <g opacity="${{st === 'pending' ? '0.42' : '1'}}">
          <rect x="${{n.x}}" y="${{n.y}}" width="${{n.w}}" height="${{n.h}}" rx="8" fill="var(--card)" stroke="${{col}}" stroke-width="${{st === 'running' ? 2.8 : 1.8}}" class="${{st === 'running' ? 'node-running' : ''}}"/>
          <rect x="${{n.x}}" y="${{n.y}}" width="6" height="${{n.h}}" rx="3" fill="${{col}}"/>
          <text x="${{n.x + 14}}" y="${{n.y + 22}}" font-size="12" font-weight="bold" fill="currentColor">${{n.title}}</text>
          <text x="${{n.x + 14}}" y="${{n.y + n.h - 12}}" font-size="12" font-weight="bold" fill="${{col}}">${{n.metric}}</text>
        </g>
      `;
    }});
    svg.innerHTML = out;
  </script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Batch portfolio live status
#
# render_live_pipeline_dag_html above targets the Antigravity chat surface: it
# pulls Tailwind from www.gstatic.com and colours itself from Antigravity's own
# CSS custom properties (--foreground, --card, --card-border). Outside that
# harness both are absent, so the widget renders as unstyled text. The renderer
# below is the portable equivalent: no external script, no inherited custom
# properties, its own light and dark rules, and a payload covering the whole
# batch rather than one programme's five stages.
# ---------------------------------------------------------------------------

BatchStageStatus = Literal["pending", "running", "done", "flagged"]

STAGE_LABELS: tuple[str, ...] = (
    "Spec sealed",
    "Phase A",
    "Phase B",
    "Verified",
    "Adjudicated",
)


class ProgrammeLiveRow(BaseModel):
    """One programme's position in the batch."""

    programme_id: str
    programme_label: str
    stage: int = Field(ge=0, le=5, default=0)
    verdict: str = ""
    spec_sha256_prefix: str = ""
    note: str = ""


class SubagentRow(BaseModel):
    """One research worker's latest reported state."""

    programme_id: str
    role: str
    state: str = "queued"
    claims: int | None = None
    total: int | None = None
    note: str = ""
    updated: str = ""


class BatchLiveStatus(BaseModel):
    """Canonical typed payload for the portable batch dashboard."""

    run_label: str
    total_programmes: int = Field(gt=0)
    completed: int = 0
    active_batch_label: str = ""
    active_subagents: list[str] = Field(default_factory=list)
    subagents: list[SubagentRow] = Field(default_factory=list)
    promote: int = 0
    revise: int = 0
    reject: int = 0
    retractions_blocked: int = 0
    snippet_only_blocked: int = 0
    unverified_quotes_rejected: int = 0
    alpha_wealth: float = 0.0
    initial_alpha: float = 0.05
    tests_recorded: int = 0
    programmes: list[ProgrammeLiveRow] = Field(default_factory=list)
    footnote: str = ""
    updated_utc: str = ""


_VERDICT_CLASS = {"PROMOTE": "v-promote", "REVISE": "v-revise", "REJECT": "v-reject"}


def _bar(count: int, total: int, cls: str, label: str) -> str:
    pct = 0.0 if total <= 0 else 100.0 * count / total
    return (
        f'<div class="barrow"><span class="barlab">{_esc(label)}</span>'
        f'<span class="bartrack"><span class="barfill {cls}" style="width:{pct:.4f}%"></span></span>'
        f'<span class="barnum">{count}</span></div>'
    )


def render_batch_portfolio_status_html(status: BatchLiveStatus) -> str:
    """Render the portable batch dashboard as one self-contained HTML document.

    Deterministic: identical payloads render byte-identical HTML. No network
    requests, no inherited CSS custom properties, no script.
    """
    total = status.total_programmes
    pct_done = 0.0 if total <= 0 else 100.0 * status.completed / total
    adjudicated = status.promote + status.revise + status.reject

    rows: list[str] = []
    for row in status.programmes:
        cells = []
        for idx, label in enumerate(STAGE_LABELS, start=1):
            if row.stage > idx:
                st = "done"
            elif row.stage == idx:
                st = "running"
            else:
                st = "pending"
            cells.append(f'<span class="pip pip-{st}" title="{_esc(label)}"></span>')
        vcls = _VERDICT_CLASS.get(row.verdict, "v-none")
        vtxt = row.verdict or "--"
        rows.append(
            '<tr>'
            f'<td class="mono dim">{_esc(row.programme_id)}</td>'
            f'<td class="nm">{_esc(row.programme_label)}</td>'
            f'<td class="pips">{"".join(cells)}</td>'
            f'<td class="mono dim sha">{_esc(row.spec_sha256_prefix)}</td>'
            f'<td><span class="verdict {vcls}">{_esc(vtxt)}</span></td>'
            f'<td class="note dim">{_esc(row.note)}</td>'
            '</tr>'
        )

    def agent_chip(row: SubagentRow) -> str:
        cls = {"done": "agent-done", "queued": "agent-idle"}.get(row.state, "agent-run")
        count = ""
        if row.claims is not None:
            count = f" {row.claims}/{row.total}" if row.total is not None else f" {row.claims}"
        title = _esc(f"{row.note} {row.updated}".strip())
        return (
            f'<span class="agent {cls}" title="{title}">'
            f"{_esc(row.programme_id)} {_esc(row.role)} {_esc(row.state)}{count}</span>"
        )

    if status.subagents:
        subagents = "".join(agent_chip(r) for r in status.subagents)
    else:
        subagents = (
            "".join(f'<span class="agent">{_esc(a)}</span>' for a in status.active_subagents)
            or '<span class="agent agent-idle">none running</span>'
        )

    wealth_pct = 0.0
    if status.initial_alpha > 0:
        wealth_pct = max(0.0, min(100.0, 100.0 * status.alpha_wealth / status.initial_alpha))

    gates = [
        ("Retractions blocked", status.retractions_blocked),
        ("Snippet-only claims blocked", status.snippet_only_blocked),
        ("Unverified quotes rejected", status.unverified_quotes_rejected),
    ]
    gate_html = "".join(
        f'<div class="gate"><span class="gnum">{v}</span>'
        f'<span class="glab">{_esc(k)}</span></div>'
        for k, v in gates
    )

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{_esc(status.run_label)}</title>
<meta name="claude:search" content="A live progress dashboard for a batch run of a falsifiable spatial target-discovery pipeline over NicheCompass gene programmes. It shows how many programmes have been adjudicated, the running counts of PROMOTE, REVISE and REJECT verdicts, the integrity gate tallies, the remaining online-FDR alpha wealth, which research subagents are running, and a per-programme table of pipeline stage, sealed specification digest and verdict. Reads as a quiet, desaturated instrument panel or batch monitor." />
<style>
  :root {{
    --ink: #1F2B34; --ink2: #33454F; --dim: #4C626D; --faint: #78909C;
    --hair: #CBD5D8; --grid: #E4E8E7; --surf: #FAFAF8; --sunk: #F2F3F0;
    --promote: #33454F; --revise: #9A8459; --reject: #9C5244; --accent: #C8792F;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --ink: #E4E8E7; --ink2: #CBD5D8; --dim: #A9B8BF; --faint: #78909C;
      --hair: #33454F; --grid: #1F2B34; --surf: #141B21; --sunk: #1A232A;
      --promote: #A9B8BF; --revise: #C8B18B; --reject: #C87A68; --accent: #C8792F;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 20px 22px 24px;
    background: var(--surf); color: var(--ink);
    font-family: {FONT_STACK};
    font-size: 13px; line-height: 1.45; -webkit-font-smoothing: antialiased;
  }}
  .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
  .dim {{ color: var(--dim); }}
  h1 {{ font-size: 15px; font-weight: 600; margin: 0 0 2px; letter-spacing: -0.01em; }}
  .sub {{ color: var(--dim); font-size: 12px; margin: 0 0 16px; }}
  .counter {{ display: flex; align-items: baseline; gap: 10px; margin: 0 0 6px; }}
  .counter b {{ font-size: 30px; font-weight: 600; letter-spacing: -0.02em;
    font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
  .counter span {{ color: var(--dim); font-size: 12px; }}
  .track {{ height: 3px; background: var(--grid); margin: 0 0 18px; }}
  .track > i {{ display: block; height: 3px; background: var(--ink2); }}
  .cols {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 22px; margin: 0 0 20px; }}
  .panel > h2 {{ font-size: 11px; font-weight: 600; letter-spacing: 0.07em;
    text-transform: uppercase; color: var(--faint); margin: 0 0 9px;
    padding-bottom: 5px; border-bottom: 1px solid var(--hair); }}
  .barrow {{ display: grid; grid-template-columns: 74px 1fr 26px; align-items: center;
    gap: 8px; margin-bottom: 5px; }}
  .barlab {{ font-size: 11px; color: var(--dim); }}
  .bartrack {{ display: block; height: 7px; background: var(--grid); }}
  .barfill {{ display: block; height: 7px; }}
  .barnum {{ font-family: {FONT_MONO}; font-size: 12px; text-align: right;
    font-variant-numeric: tabular-nums; }}
  .b-promote {{ background: var(--promote); }}
  .b-revise {{ background: var(--revise); }}
  .b-reject {{ background: var(--reject); }}
  .gate {{ display: flex; align-items: baseline; gap: 8px; margin-bottom: 5px; }}
  .gnum {{ font-family: {FONT_MONO}; font-size: 15px; min-width: 22px;
    font-variant-numeric: tabular-nums; }}
  .glab {{ font-size: 11px; color: var(--dim); }}
  .wealth {{ height: 7px; background: var(--grid); margin: 2px 0 7px; }}
  .wealth > i {{ display: block; height: 7px; background: var(--accent); }}
  .agent {{ display: inline-block; font-family: {FONT_MONO}; font-size: 11px;
    padding: 2px 7px; margin: 0 5px 5px 0; border: 1px solid var(--hair);
    color: var(--ink2); }}
  .agent-idle {{ color: var(--faint); border-style: dashed; }}
  .agent-run {{ border-color: var(--accent); color: var(--ink); }}
  .agent-done {{ color: var(--dim); background: var(--sunk); }}
  table {{ width: 100%; border-collapse: collapse; }}
  th {{ font-size: 10px; font-weight: 600; letter-spacing: 0.07em; text-transform: uppercase;
    color: var(--faint); text-align: left; padding: 0 8px 6px 0;
    border-bottom: 1px solid var(--hair); white-space: nowrap; }}
  td {{ padding: 5px 8px 5px 0; border-bottom: 1px solid var(--grid); vertical-align: top; }}
  td.nm {{ font-weight: 500; }}
  td.sha {{ font-size: 11px; }}
  td.note {{ font-size: 11px; }}
  .pips {{ white-space: nowrap; }}
  .pip {{ display: inline-block; width: 9px; height: 9px; margin-right: 3px;
    border: 1px solid var(--faint); }}
  .pip-done {{ background: var(--ink2); border-color: var(--ink2); }}
  .pip-running {{ background: var(--accent); border-color: var(--accent); }}
  .pip-pending {{ background: transparent; }}
  .verdict {{ display: inline-block; font-size: 10px; font-weight: 600;
    letter-spacing: 0.05em; padding: 1px 6px; border: 1px solid currentColor; }}
  .v-promote {{ color: var(--promote); }}
  .v-revise {{ color: var(--revise); }}
  .v-reject {{ color: var(--reject); }}
  .v-none {{ color: var(--faint); border-style: dashed; }}
  footer {{ margin-top: 16px; padding-top: 10px; border-top: 1px solid var(--hair);
    font-size: 11px; color: var(--faint); display: flex; justify-content: space-between;
    gap: 14px; flex-wrap: wrap; }}
</style>
</head>
<body>
  <h1>{_esc(status.run_label)}</h1>
  <p class="sub">{_esc(status.active_batch_label)}</p>

  <div class="counter"><b>{status.completed} / {total}</b><span>programmes adjudicated</span></div>
  <div class="track"><i style="width:{pct_done:.4f}%"></i></div>

  <div class="cols">
    <div class="panel">
      <h2>Adjudication</h2>
      {_bar(status.promote, max(adjudicated, 1), "b-promote", "PROMOTE")}
      {_bar(status.revise, max(adjudicated, 1), "b-revise", "REVISE")}
      {_bar(status.reject, max(adjudicated, 1), "b-reject", "REJECT")}
    </div>
    <div class="panel">
      <h2>Integrity gates</h2>
      {gate_html}
    </div>
    <div class="panel">
      <h2>Online-FDR alpha wealth</h2>
      <div class="counter" style="margin-bottom:0"><b style="font-size:19px">{status.alpha_wealth:.5f}</b>
        <span>of {status.initial_alpha:.3f}</span></div>
      <div class="wealth"><i style="width:{wealth_pct:.4f}%"></i></div>
      <div class="glab">{status.tests_recorded} tests on the shared ledger</div>
    </div>
    <div class="panel">
      <h2>Subagents running</h2>
      {subagents}
    </div>
  </div>

  <table>
    <thead><tr>
      <th>ID</th><th>Programme</th><th>Stage</th><th>Spec SHA-256</th><th>Verdict</th><th>Note</th>
    </tr></thead>
    <tbody>{"".join(rows)}</tbody>
  </table>

  <footer><span>{_esc(status.footnote)}</span><span class="mono">{_esc(status.updated_utc)}</span></footer>
</body>
</html>
"""
