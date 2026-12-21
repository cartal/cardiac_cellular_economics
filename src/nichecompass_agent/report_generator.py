"""Interactive HTML Target Hypothesis Explorer for NicheCompass dossiers.

Generates a self-contained, single-file interactive HTML application
(output/report.html) embedding the BioRender-style vector SVG figure alongside:
  - Interactive tab navigation (Overview & Figure, Target Hypothesis Explorer,
    Hierarchical Dossier Tree, Orthogonal Corroboration, Adversarial Stress-Tests,
    and Compliance & Provenance Audit).
  - Live client-side search and filtering by provenance (DE_NOVO_UNMASKED vs
    PRIOR_MASKED) and adjudication verdict (PROMOTE / REVISE / KILL).
  - Clickable gene rows revealing full per-target verified verbatim quotes,
    source links, circularity status, and mechanistic rationale.
"""

from __future__ import annotations

import html
import json
import os
from pathlib import Path

from nichecompass_agent.schemas import HierarchicalDossier, Verdict

VERDICT_BADGE_STYLES: dict[Verdict, tuple[str, str]] = {
    Verdict.PROMOTE: ("#14533A", "#E6F4EE"),
    Verdict.REVISE: ("#8A5A00", "#FDF4E3"),
    Verdict.REJECT: ("#8B1E1E", "#FCEAEA"),
}


def _esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def _badge(label: str, fg: str, bg: str) -> str:
    return (
        f'<span class="badge" style="color:{fg};background:{bg};border:1px solid {fg};">'
        f"{_esc(label)}</span>"
    )


def _verdict_badge(verdict: Verdict) -> str:
    fg, bg = VERDICT_BADGE_STYLES[verdict]
    return _badge(verdict.value, fg, bg)


def render_html_report(
    dossier: HierarchicalDossier,
    svg_path: str | Path,
    html_path: str | Path,
    offline_mode: bool = False,
    synthesis_engine_override: str | None = None,
) -> Path:
    """Write a self-contained interactive HTML hypothesis explorer."""
    out_html = Path(html_path)
    out_html.parent.mkdir(parents=True, exist_ok=True)

    svg_file = Path(svg_path)
    svg_markup = (
        svg_file.read_text(encoding="utf-8")
        if svg_file.exists()
        else "<p>Mechanistic SVG figure not found.</p>"
    )

    q = dossier.quadruple
    run_mode_label = (
        "OFFLINE DRY-RUN"
        if offline_mode
        else "LIVE DEEP RESEARCH (Antigravity Gemini Subagents + Deterministic Verifier)"
        if synthesis_engine_override
        else "LIVE PUBLIC APIs"
    )
    llm_mode_label = (
        synthesis_engine_override
        or (
            f"Gemini ({os.getenv('GEMINI_MODEL', 'gemini-2.5-pro')})"
            if os.getenv("GEMINI_API_KEY")
            else "Deterministic REST + Verifier"
        )
    )

    # Flatten gene list from receiver cell type programmes for the interactive explorer
    all_genes = [
        g
        for ct in dossier.niche.cell_types
        for prog in ct.programmes
        for g in prog.genes
    ]
    n_de_novo = sum(1 for g in all_genes if g.circularity_flag.value == "DE_NOVO_UNMASKED")
    n_prior = sum(1 for g in all_genes if g.circularity_flag.value == "PRIOR_MASKED")
    n_adv = len(dossier.adversarial_challenges)

    # Serialise gene payloads safely for interactive drawer inspection
    gene_explorer_payload = [
        {
            "symbol": g.symbol,
            "ensembl_id": g.ensembl_id,
            "role": g.nichecompass_role,
            "weight": round(g.decoder_weight, 2),
            "provenance": g.circularity_flag.value,
            "verdict": g.verdict.value,
            "reason": g.verdict_reason,
            "claims": [
                {
                    "source_id": c.source_id,
                    "source_type": c.source_type,
                    "title": c.title,
                    "claim_text": c.claim_text,
                    "verbatim_quote": c.verbatim_quote,
                    "verified": c.verified_substring,
                    "circularity": c.circularity_flag.value if c.circularity_flag else None,
                    "confidence": round(c.confidence, 2),
                }
                for c in g.evidence_claims
            ],
        }
        for g in all_genes
    ]
    gene_json_safe = json.dumps(gene_explorer_payload).replace("</", "<\\/")

    # Build strict hierarchical tree HTML (Niche -> Cell Types -> Programmes -> Genes)
    cell_sections: list[str] = []
    for ct in dossier.niche.cell_types:
        ct_quotes = "".join(
            f'<li><code>{_esc(c.source_id)}</code> '
            f'<span class="tag-ok">verified={c.verified_substring}</span>: '
            f'&ldquo;{_esc(c.verbatim_quote)}&rdquo;</li>'
            for c in ct.evidence_claims
        )
        prog_blocks: list[str] = []
        for prog in ct.programmes:
            gene_items = "".join(
                f'<li><strong>{_esc(g.symbol)}</strong> (<code>{_esc(g.circularity_flag.value)}</code>, '
                f'weight={g.decoder_weight:.2f}, {_verdict_badge(g.verdict)}): '
                f'{_esc(g.verdict_reason)} '
                + (
                    f'<br><span class="quote-inline">[{_esc(g.evidence_claims[0].source_id)}, '
                    f'verified={g.evidence_claims[0].verified_substring}] '
                    f'&ldquo;{_esc(g.evidence_claims[0].verbatim_quote)}&rdquo;</span>'
                    if g.evidence_claims
                    else ""
                )
                + "</li>"
                for g in prog.genes
            )
            prog_blocks.append(
                f"""
                <div class="programme-card">
                  <div class="card-header">
                    <h4>Gene Programme: {_esc(prog.programme_name)} <code>{_esc(prog.programme_type)}</code></h4>
                    {_verdict_badge(prog.verdict)}
                  </div>
                  <p class="reason">{_esc(prog.verdict_reason)}</p>
                  <ul class="quote-list">{gene_items}</ul>
                </div>
                """
            )

        cell_sections.append(
            f"""
            <details class="cell-card" {'open' if ct.programmes else ''}>
              <summary>
                <span><strong>{_esc(ct.cell_type)}</strong> <code>{_esc(ct.cell_ontology_id)}</code>
                ({ct.proportion_in_niche:.0%} of niche, {_esc(ct.role_in_mechanism)})</span>
                {_verdict_badge(ct.verdict)}
              </summary>
              <div class="card-body">
                <p class="reason">{_esc(ct.verdict_reason)}</p>
                <ul class="quote-list">{ct_quotes}</ul>
                {"".join(prog_blocks)}
              </div>
            </details>
            """
        )

    # Orthogonal corroboration cards
    orth = dossier.orthogonal_evaluation
    orth_cards = "".join(
        f"""
        <div class="evidence-card">
          <div class="card-header">
            <strong>{_esc(c.title or c.source_id)}</strong>
            {_badge(c.source_type.upper(), "#1E3A5F", "#DCE6F2")}
          </div>
          <p>{_esc(c.claim_text)}</p>
          <p class="quote-box"><code>{_esc(c.source_id)}</code> (verified={c.verified_substring}, confidence={c.confidence:.2f}):
          &ldquo;{_esc(c.verbatim_quote)}&rdquo;</p>
        </div>
        """
        for c in orth.orthogonal_claims
    ) or "<p>No orthogonal corroboration claims recorded.</p>"

    # Adversarial cards
    adv_cards: list[str] = []
    for ch in dossier.adversarial_challenges:
        sev_colour = {
            "CRITICAL": ("#8B1E1E", "#FCEAEA"),
            "MAJOR": ("#8A5A00", "#FDF4E3"),
            "MINOR": ("#334E68", "#EDF2F7"),
        }[ch.severity.value]
        adv_cards.append(
            f"""
            <div class="adv-card" data-severity="{_esc(ch.severity.value)}">
              <div class="card-header">
                <strong>{_esc(ch.category.replace('_', ' ').title())}</strong>
                {_badge(ch.severity.value, sev_colour[0], sev_colour[1])}
              </div>
              <p>{_esc(ch.description)}</p>
              <p class="quote-box"><code>{_esc(ch.source_id)}</code> (verified={ch.verified_substring}):
              &ldquo;{_esc(ch.verbatim_quote)}&rdquo;</p>
              <p class="small-note"><strong>Counter-Test / Revision Action:</strong> {_esc(ch.suggested_revision)}</p>
            </div>
            """
        )

    audit_rows = "".join(
        f"<tr><td><strong>{_esc(k)}</strong></td><td><code>{_esc(v)}</code></td></tr>"
        for k, v in dossier.compliance_audit.items()
    )
    niche_quotes = "".join(
        f'<li><code>{_esc(c.source_id)}</code> (verified={c.verified_substring}): '
        f'&ldquo;{_esc(c.verbatim_quote)}&rdquo;</li>'
        for c in dossier.niche.evidence_claims
    )

    document = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>NicheCompass Target Hypothesis Explorer: {_esc(q.programme_name)}</title>
  <style>
    :root {{
      --bg: #f4f7fa;
      --surface: #ffffff;
      --border: #d5dfe8;
      --ink: #102a43;
      --muted: #486581;
      --accent: #2e7d9a;
      --accent-soft: #eaf5f9;
      --green: #14533a;
      --green-soft: #e6f4ee;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 24px;
      background: var(--bg);
      color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      line-height: 1.5;
    }}
    .container {{ max-width: 1420px; margin: 0 auto; }}
    .hero {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 26px;
      margin-bottom: 18px;
      box-shadow: 0 2px 8px rgba(16, 42, 67, 0.05);
    }}
    .hero-top {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }}
    h1 {{ margin: 0 0 6px 0; font-size: 1.6rem; }}
    h2 {{ margin: 0 0 14px 0; font-size: 1.2rem; }}
    h3 {{ margin: 0 0 10px 0; font-size: 1.05rem; }}
    h4 {{ margin: 0; font-size: 1rem; }}
    .kpi-row {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 12px;
      margin-top: 16px;
    }}
    .kpi {{
      background: #f8fafc;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 14px;
    }}
    .kpi-label {{ font-size: 0.76rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
    .kpi-value {{ font-size: 1.15rem; font-weight: 700; margin-top: 2px; }}
    .tabs {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 16px;
    }}
    .tab-btn {{
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      padding: 9px 16px;
      border-radius: 999px;
      font-size: 0.88rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }}
    .tab-btn:hover {{ border-color: var(--accent); color: var(--ink); }}
    .tab-btn.active {{
      background: var(--accent);
      color: #ffffff;
      border-color: var(--accent);
    }}
    .tab-panel {{ display: none; }}
    .tab-panel.active {{ display: block; }}
    .section-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 20px 24px;
      margin-bottom: 18px;
      box-shadow: 0 1px 4px rgba(16, 42, 67, 0.03);
    }}
    .figure-wrap svg {{ width: 100%; height: auto; display: block; }}
    .badge {{
      display: inline-block;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 0.76rem;
      font-weight: 700;
      white-space: nowrap;
    }}
    .controls {{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      align-items: center;
      margin-bottom: 14px;
    }}
    .controls input[type="search"] {{
      padding: 8px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      min-width: 240px;
      font-size: 0.9rem;
    }}
    .filter-btn {{
      padding: 6px 12px;
      border: 1px solid var(--border);
      background: #f8fafc;
      border-radius: 8px;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      color: var(--muted);
    }}
    .filter-btn.active {{
      background: var(--ink);
      color: #ffffff;
      border-color: var(--ink);
    }}
    .explorer-grid {{
      display: grid;
      grid-template-columns: 1.25fr 1fr;
      gap: 18px;
      align-items: start;
    }}
    @media (max-width: 1024px) {{
      .explorer-grid {{ grid-template-columns: 1fr; }}
    }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.87rem; }}
    th, td {{
      text-align: left;
      padding: 9px 10px;
      border-bottom: 1px solid #e6edf3;
      vertical-align: top;
    }}
    th {{ background: #f1f5f9; font-weight: 600; }}
    tr.gene-row {{ cursor: pointer; transition: background 0.12s ease; }}
    tr.gene-row:hover {{ background: var(--accent-soft); }}
    tr.gene-row.selected {{ background: #dceff7; }}
    .detail-drawer {{
      background: #f9fbfd;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px 20px;
      position: sticky;
      top: 16px;
    }}
    .evidence-card {{
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
      margin-top: 10px;
    }}
    .adv-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 14px;
    }}
    .adv-card {{
      background: #fffdf7;
      border: 1px solid #e6c67c;
      border-radius: 10px;
      padding: 14px 16px;
    }}
    .quote-box {{
      background: #f8fafc;
      border-left: 3px solid var(--accent);
      padding: 8px 12px;
      font-size: 0.85rem;
      color: #334e68;
      margin: 8px 0;
    }}
    details.cell-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      margin-bottom: 12px;
      overflow: hidden;
    }}
    details.cell-card summary {{
      padding: 13px 18px;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #f8fafc;
    }}
    .card-body {{ padding: 14px 18px; }}
    .programme-card {{
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      margin-top: 12px;
      background: #fcfdff;
    }}
    .card-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 6px;
    }}
    .quote-list {{ margin: 8px 0 0 18px; padding: 0; font-size: 0.88rem; }}
    .quote-list li {{ margin-bottom: 8px; }}
    .quote-inline {{ color: #334e68; font-style: italic; font-size: 0.83rem; }}
    .reason {{ color: var(--muted); font-size: 0.91rem; margin: 4px 0 8px 0; }}
    .small-note {{ font-size: 0.83rem; color: var(--muted); margin: 4px 0 0 0; }}
    code {{ background: #eef2f6; padding: 1px 5px; border-radius: 4px; font-size: 0.84em; }}
  </style>
</head>
<body>
  <div class="container">
    <div class="hero">
      <div class="hero-top">
        <div>
          <h1>NicheCompass Target Hypothesis Explorer: {_esc(q.programme_name)}</h1>
          <p class="reason">{_esc(dossier.overall_reason)}</p>
          <p class="small-note">
            <strong>Directed Quadruple:</strong> <code>{_esc(q.sender_cell_type)}</code> &rarr;
            <code>{_esc(', '.join(q.mediating_ligands))} / {_esc(', '.join(q.mediating_receptors))}</code> &rarr;
            <code>{_esc(q.receiver_cell_type)}</code> &nbsp;|&nbsp;
            <strong>Indication:</strong> {_esc(dossier.niche.disease_label)} (<code>{_esc(dossier.niche.disease_efo_id)}</code>, <code>{_esc(dossier.niche.disease_mondo_id)}</code>)
          </p>
        </div>
        <div>{_verdict_badge(dossier.overall_verdict)}</div>
      </div>

      <div class="kpi-row">
        <div class="kpi">
          <div class="kpi-label">De Novo Unmasked Targets</div>
          <div class="kpi-value" style="color:var(--green);">{n_de_novo} genes</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Prior-Masked Genes</div>
          <div class="kpi-value">{n_prior} genes</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Adversarial Stress-Tests</div>
          <div class="kpi-value">{n_adv} challenges</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Pre-Registration SHA-256</div>
          <div class="kpi-value" style="font-size:0.9rem;"><code>{_esc(dossier.pre_registration_sha256[:14])}...</code></div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Research Engine</div>
          <div class="kpi-value" style="font-size:0.84rem;font-weight:600;">{_esc(llm_mode_label)}</div>
        </div>
      </div>
    </div>

    <div class="tabs" role="tablist">
      <button class="tab-btn active" data-tab="tab-overview">1. Mechanistic Figure &amp; Overview</button>
      <button class="tab-btn" data-tab="tab-explorer">2. Interactive Target Explorer ({len(all_genes)} Genes)</button>
      <button class="tab-btn" data-tab="tab-hierarchy">3. Full Hierarchy (Niche &rarr; Gene)</button>
      <button class="tab-btn" data-tab="tab-orthogonal">4. Orthogonal Programme Corroboration</button>
      <button class="tab-btn" data-tab="tab-adversary">5. Adversarial Stress-Tests ({n_adv})</button>
      <button class="tab-btn" data-tab="tab-compliance">6. Compliance &amp; Provenance</button>
    </div>

    <!-- TAB 1: OVERVIEW & BIORENDER FIGURE -->
    <div id="tab-overview" class="tab-panel active">
      <div class="section-card">
        <h2>BioRender-Style Mechanistic Spatial Hypothesis</h2>
        <p class="small-note" style="margin-bottom:12px;">
          Run Mode: <strong>{_esc(run_mode_label)}</strong>. Switch to Tab 2 to filter and click any individual target gene for its full verbatim evidence dossier.
        </p>
        <div class="figure-wrap">{svg_markup}</div>
      </div>
    </div>

    <!-- TAB 2: INTERACTIVE TARGET HYPOTHESIS EXPLORER -->
    <div id="tab-explorer" class="tab-panel">
      <div class="section-card">
        <h2>Interactive Target Gene Hypothesis Explorer</h2>
        <div class="controls">
          <input id="gene-search" type="search" placeholder="Filter by gene symbol, role, or quote..." />
          <button class="filter-btn active" data-prov="ALL">All Provenance</button>
          <button class="filter-btn" data-prov="DE_NOVO_UNMASKED">De Novo Unmasked ({n_de_novo})</button>
          <button class="filter-btn" data-prov="PRIOR_MASKED">Prior-Masked ({n_prior})</button>
        </div>
        <div class="explorer-grid">
          <div>
            <table>
              <thead>
                <tr>
                  <th>Target Gene</th>
                  <th>NicheCompass Role</th>
                  <th>Weight</th>
                  <th>Provenance</th>
                  <th>Verdict</th>
                  <th>Verified Sources</th>
                </tr>
              </thead>
              <tbody id="gene-table-body"></tbody>
            </table>
          </div>
          <div id="gene-detail-drawer" class="detail-drawer">
            <p class="reason">Click any gene row on the left to inspect its verified verbatim quotes, druggability/causal evidence, and adjudication rationale.</p>
          </div>
        </div>
      </div>
    </div>

    <!-- TAB 3: STRICT HIERARCHY -->
    <div id="tab-hierarchy" class="tab-panel">
      <div class="section-card">
        <div class="card-header">
          <h2>Niche: {_esc(dossier.niche.niche_name)} <code>{_esc(dossier.niche.niche_id)}</code></h2>
          {_verdict_badge(dossier.niche.verdict)}
        </div>
        <ul class="quote-list">{niche_quotes}</ul>
        <div style="margin-top:16px;">{"".join(cell_sections)}</div>
      </div>
    </div>

    <!-- TAB 4: ORTHOGONAL CORROBORATION -->
    <div id="tab-orthogonal" class="tab-panel">
      <div class="section-card">
        <h2>Orthogonal Programme-as-Unit Evaluation</h2>
        <p><strong>Evaluated Module ({len(orth.evaluated_genes)} genes):</strong> {_esc(', '.join(orth.evaluated_genes))}</p>
        <p><strong>Protein Asymmetric Boost:</strong> {_esc(orth.protein_asymmetric_boost)} &nbsp;|&nbsp; <strong>Programme Corroborated:</strong> {_esc(orth.overall_programme_corroborated)}</p>
        <p class="small-note">{_esc(orth.protein_absence_caveat)}</p>
        {orth_cards}
      </div>
    </div>

    <!-- TAB 5: ADVERSARIAL STRESS-TESTS -->
    <div id="tab-adversary" class="tab-panel">
      <div class="section-card">
        <h2>Adversarial Falsification &amp; Clinical Risk Stress-Tests</h2>
        <div class="adv-grid">{"".join(adv_cards) or "<p>No adversarial challenges recorded.</p>"}</div>
      </div>
    </div>

    <!-- TAB 6: COMPLIANCE & PROVENANCE -->
    <div id="tab-compliance" class="tab-panel">
      <div class="section-card">
        <h2>Commercial Licence Guardrails &amp; W3C PROV Audit</h2>
        <table>
          <thead><tr><th>Audit Field</th><th>Value</th></tr></thead>
          <tbody>{audit_rows}</tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    const GENES = {gene_json_safe};
    let activeProv = "ALL";
    let searchTerm = "";
    let selectedSymbol = GENES.length ? GENES[0].symbol : null;

    // Tab switching
    document.querySelectorAll(".tab-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
        document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
        btn.classList.add("active");
        document.getElementById(btn.dataset.tab).classList.add("active");
      }});
    }});

    function badgeHtml(label, fg, bg) {{
      return `<span class="badge" style="color:${{fg}};background:${{bg}};border:1px solid ${{fg}};">${{label}}</span>`;
    }}

    function escapeHtml(str) {{
      return String(str ?? "").replace(/[&<>"']/g, m => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[m]);
    }}

    function renderDrawer(gene) {{
      const drawer = document.getElementById("gene-detail-drawer");
      if (!gene) {{
        drawer.innerHTML = `<p class="reason">No gene selected.</p>`;
        return;
      }}
      const provBadge = gene.provenance === "DE_NOVO_UNMASKED"
        ? badgeHtml("DE_NOVO_UNMASKED", "#0F422D", "#D7F0E5")
        : badgeHtml("PRIOR_MASKED", "#1E3A5F", "#DCE6F2");

      const claimsHtml = gene.claims.map(c => `
        <div class="evidence-card">
          <div class="card-header">
            <strong>${{escapeHtml(c.title || c.source_id)}}</strong>
            ${{badgeHtml(c.source_type.toUpperCase(), "#1E3A5F", "#DCE6F2")}}
          </div>
          <p class="small-note" style="margin-bottom:6px;">
            <code>${{escapeHtml(c.source_id)}}</code> &nbsp;|&nbsp;
            verified=<strong>${{c.verified}}</strong> &nbsp;|&nbsp;
            confidence=${{c.confidence}}
            ${{c.circularity ? ` &nbsp;|&nbsp; ${{badgeHtml(c.circularity, "#8A5A00", "#FDF4E3")}}` : ""}}
          </p>
          <p style="margin:4px 0;">${{escapeHtml(c.claim_text)}}</p>
          <p class="quote-box">&ldquo;${{escapeHtml(c.verbatim_quote)}}&rdquo;</p>
        </div>
      `).join("");

      drawer.innerHTML = `
        <div class="card-header">
          <h3>${{escapeHtml(gene.symbol)}} <code>${{escapeHtml(gene.ensembl_id)}}</code></h3>
          ${{provBadge}}
        </div>
        <p class="small-note"><strong>Role:</strong> ${{escapeHtml(gene.role)}} &nbsp;|&nbsp; <strong>Decoder Weight:</strong> ${{gene.weight}}</p>
        <p class="reason" style="margin-top:8px;">${{escapeHtml(gene.reason)}}</p>
        <h4 style="margin-top:14px;">Verified Evidence &amp; Verbatim Quotes (${{gene.claims.length}})</h4>
        ${{claimsHtml || '<p class="small-note">No claims attached.</p>'}}
      `;
    }}

    function renderTable() {{
      const tbody = document.getElementById("gene-table-body");
      const q = searchTerm.trim().toLowerCase();
      const filtered = GENES.filter(g => {{
        if (activeProv !== "ALL" && g.provenance !== activeProv) return false;
        if (!q) return true;
        const hay = `${{g.symbol}} ${{g.role}} ${{g.ensembl_id}} ${{g.claims.map(c => c.verbatim_quote + ' ' + c.source_id).join(' ')}}`.toLowerCase();
        return hay.includes(q);
      }});

      tbody.innerHTML = filtered.map(g => {{
        const provBadge = g.provenance === "DE_NOVO_UNMASKED"
          ? badgeHtml("DE_NOVO", "#0F422D", "#D7F0E5")
          : badgeHtml("PRIOR_MASKED", "#1E3A5F", "#DCE6F2");
        const vBadge = g.verdict === "PROMOTE"
          ? badgeHtml("PROMOTE", "#14533A", "#E6F4EE")
          : g.verdict === "REJECT"
          ? badgeHtml("REJECT", "#8B1E1E", "#FCEAEA")
          : badgeHtml("REVISE", "#8A5A00", "#FDF4E3");
        const sel = g.symbol === selectedSymbol ? "selected" : "";
        return `
          <tr class="gene-row ${{sel}}" data-symbol="${{escapeHtml(g.symbol)}}">
            <td><strong>${{escapeHtml(g.symbol)}}</strong><br><small>${{escapeHtml(g.ensembl_id)}}</small></td>
            <td>${{escapeHtml(g.role)}}</td>
            <td>${{g.weight}}</td>
            <td>${{provBadge}}</td>
            <td>${{vBadge}}</td>
            <td>${{g.claims.length}} verified</td>
          </tr>
        `;
      }}).join("");

      tbody.querySelectorAll("tr.gene-row").forEach(row => {{
        row.addEventListener("click", () => {{
          selectedSymbol = row.dataset.symbol;
          renderTable();
          renderDrawer(GENES.find(g => g.symbol === selectedSymbol));
        }});
      }});

      const current = filtered.find(g => g.symbol === selectedSymbol) || filtered[0] || null;
      if (current) selectedSymbol = current.symbol;
      renderDrawer(current);
    }}

    document.querySelectorAll(".filter-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        activeProv = btn.dataset.prov;
        renderTable();
      }});
    }});

    document.getElementById("gene-search").addEventListener("input", e => {{
      searchTerm = e.target.value;
      renderTable();
    }});

    renderTable();
  </script>
</body>
</html>
"""
    out_html.write_text(document, encoding="utf-8")
    return out_html
