---
name: nichecompass-target-discovery
description: >-
  Non-filtering, falsifiable Tier 2 multi-agentic workflow that turns NicheCompass
  spatial gene programmes and niche community metadata into an explicit,
  prioritised inventory of mechanistic target hypotheses (T1H1, T2H1, T3H1)
  grounded in their spatial communities and resident cells, complete with
  Strong Spots, Weak Spots, BioRender-style mechanism figures (SVG + 300 DPI
  PNG), RO-Crate 1.3 provenance, and an interactive HTML Target Hypothesis
  Explorer. Enforces strict gemini/ vs claude/ workspace isolation, executable
  worker contracts, live retraction/preprint deduplication, snippet-only
  blocking, ClinicalTrials.gov v2 screening, and online-FDR control with zero
  external API keys.
---

# NicheCompass Spatial Target Discovery Skill (Tiered Hypothesis Synthesis Architecture)

Use this skill whenever the user supplies NicheCompass spatial gene programme outputs (raw `.h5ad` sections or JSON fixtures) and requires a reproducible, audited, visualisation-first inventory of mechanistic target hypotheses grounded in spatial niches and cell populations.

## Mandatory Standards
1. **Non-Filtering Tiered Hypothesis Synthesis (`T1H1`, `T2H1`, `T3H1`)**:
   - **Inform, Never Filter Out:** Always tell the user upfront **how many target hypotheses** could be assembled from the selected gene programmes across priority tiers (`Tier 1: T1H1, T1H2...`, `Tier 2: T2H1, T2H2...`, `Tier 3: T3H1, T3H2...`), rather than discarding hypotheses on their behalf.
   - **Evidence Pillars, Not Vetoes:** Tractability (Open Targets v4), bioinformatics and panel caveats, causal signalling (SIGNOR 4.0, commercial OmniPath, Reactome), orthogonal atlases / HPA v25.1, clinical trials / safety (ClinicalTrials.gov v2), and literature contradictions are **evidence added to build and profile each hypothesis** (explicitly labelled as **Strong Spots** and **Weak Spots** with concrete de-risking experiments), never hard filters that discard a hypothesis.
   - **Many-to-One or One-to-One Programme Mapping:** Synthesise a single target hypothesis from **multiple converging gene programmes** whenever biological axes converge (for example, combining a de novo add-on programme with related prior lipid/ECM programmes) OR from **a single gene programme** when distinct.
   - **Literature Builds Hypotheses:** Use Phase A literature/causal/orthogonal research and Phase B adversarial cross-examination to construct, refine, and stress-test each hypothesis's Strong Spots and Weak Spots.
2. **Niche Community & Cellular Grounding**:
   - Always use the NicheCompass niche/community metadata (`niche_metadata` and `cellular_composition`) to explicitly identify **which spatial community (niche)** and **which resident cells within that community** (`Primary Sender`, `Primary Receiver`, `Co-Involved Effector`, and `Niche Context / Bystander`, with Cell Ontology IDs, community shares `%`, and spatial neighbours) participate in every mechanistic target hypothesis.
   - Preserve the full hierarchy `Spatial Community (Niche) -> Involved Cells in Community -> Contributing Gene Programme(s) -> Target Hypothesis (T#H#) & Genes`. Separate `PRIOR_MASKED` genes from `DE_NOVO_UNMASKED` add-on genes, tagging OmniPath/NicheNet overlap strictly as `PRIOR_RECOVERY`.
3. **Mandatory Workspace Isolation (`gemini/` vs `claude/`)**:
   - **Gemini / Antigravity runs MUST write all work exclusively under `gemini/`**: `gemini/data/<run_id>/`, `gemini/output/<run_id>/`, and `gemini/scripts/<run_id>/`.
   - **Claude runs MUST write all work exclusively under `claude/`**: `claude/data/<run_id>/`, `claude/output/<run_id>/`, and `claude/scripts/<run_id>/`.
   - Never write run outputs, cohorts, or helper scripts into the shared root `output/`, `data/`, or `scripts/` directories. Read shared raw datasets from `data/raw/` and `data/gp_source/` in read-only mode. Use `nichecompass_agent.skill_runner.resolve_agent_workspace_dir("gemini", ...)` (or `"claude"`) in scripts.
4. **British Academic English**: Write all prose, labels, and reports in formal British Academic English without em dashes. Never use colloquial or aggressive terms such as "kill"; reserve "fatal" strictly for quoting or reporting documented clinical mortality.
5. **Visualisation-First Design**: Prioritise quantitative SVG figures, community-to-cell maps, heatmaps, and matrices over static prose. Every analytical dimension (community-cell-hypothesis SVG map, mechanistic pathway diagram, decoder weights and tractability, gene-by-atlas heatmap, Strong/Weak Spot risk matrix, and governance audit) must be rendered interactively with click-to-inspect verified verbatim citations.
6. **Factual Integrity & Reproducibility Gates (Preserved Without Filtering Out Hypotheses)**:
   - **No multi-agent debate or majority voting**: Use centralised orchestrator-worker topology with isolated workers and deterministic verification.
   - **Executable Worker Delegation Contracts**: Every subagent receives an explicit scope, allowed/excluded source partition, call cap, and era-stratified retrieval directive (countering the Matthew Effect so recent 2024 to 2026 spatial studies and negative replications are not buried by older reviews).
   - **Hard Block on Snippet-Only Citations ("Retrieved but Not Read")**: Tag every claim with `retrieval_depth` (`full_text_xml`, `abstract`, `registry_record`, `snippet_only`); `snippet_only` claims are automatically blocked from verification.
   - **Deterministic Retraction & Preprint-Lineage Gate**: Screen all cited PMIDs/DOIs via PubMed and Crossref (`compliance/integrity_gate.py`) and collapse preprint-to-journal duplicates so no study is counted twice.
   - **Tier 2 Research Depth Standards**: Target at least **6 unique primary literature sources**, **>= 75% de novo gene coverage**, **>= 4 verified adversarial stress-test observations** (clinical safety/efficacy, competing ligands, cellular attribution, spatial/functional contradiction), and **>= 1 `full_text_xml` primary source** per deeply researched programme; record any residual deficits transparently as Weak Spots rather than discarding the hypothesis.
   - **Strict 1-Programme-Per-4-Subagents Isolation**: Never cram multiple gene programmes into one Phase A/B subagent. Run **4 dedicated subagents per deeply researched programme**, then synthesise single-GP and multi-GP target hypotheses (`T1H1`, `T2H1`, `T3H1`) at Stage 4.
   - **Standardised Pluggable Deep-Discovery Provider & Batch Uniformity Guard**: Enforce a single uniform discovery provider across all programmes in a run (`--discovery-provider open_citation_graph` on Antigravity/open environments using `scripts/batch_25/open_discovery.py` over OpenAlex CC0 + Europe PMC + 1-hop citation-graph snowballing; or `--discovery-provider undermind` on Claude when all programmes have `undermind_dois.txt`), recording `discovery_manifest.json` for RO-Crate 1.3 provenance.
   - **Commercial Licence Hygiene**: Exclude SemMedDB, Enrichr, ARCHS4, KEGG, COSMIC, OncoKB, DisGeNET, Human Cytokine Dictionary (CC BY-NC 4.0), and `decoupler.viper`. Hardcode `license=commercial` on OmniPath and strip non-commercial HPA third-party subsets.

## Execution Procedure

### Step 0: Auto-Open Reproducible Real-Time Pipeline Visualiser Inline in Chat
**Strict UI Reproducibility Mandate**: NEVER hand-write ad-hoc HTML, cards, or progress bars for `pipeline_live_status.html`. Always generate its HTML deterministically via `nichecompass_agent.ui_templates.render_live_pipeline_dag_html(PipelineLiveStatus(...))` so every run across every chat renders the exact same canonical 5-stage, 12-node SVG DAG:
```bash
source env/load_env.sh agent
python3 -c "from nichecompass_agent.ui_templates import PipelineLiveStatus, render_live_pipeline_dag_html; print(render_live_pipeline_dag_html(PipelineLiveStatus(programme_label='MY_DATASET', current_stage=1, stage_subtitle='Stage 1: Profiling niches, resident cells, and spatial evidence...', batch_summary='Hypotheses: pending')))"
```
Write that exact returned HTML string to `<artifact_dir>/pipeline_live_status.html` using `write_file` (`UserFacing: true`, `RequestFeedback: false`) and **immediately embed it inline in chat via `<agent-embed src="file:///<artifact_dir>/pipeline_live_status.html"></agent-embed>`**. Re-render and re-embed at each phase transition (Stage 1 -> Stage 2 Phase A -> Stage 3 Phase B -> Stage 4 Verification & Tiered Hypothesis Synthesis -> Stage 5 Complete) alongside `update_steps`.

### Step 1: Workspace Setup, Niche Community Profiling & Computed Spatial Statistics
1. Set your isolated workspace root strictly under `gemini/` (for Gemini/Antigravity runs) or `claude/` (for Claude runs), e.g., `RUN_ROOT=gemini` and `RUN_ID=<dataset_run_id>`:
   - Fixtures & cohorts: `$RUN_ROOT/data/$RUN_ID/` and `$RUN_ROOT/data/cohorts/`
   - Outputs & dossiers: `$RUN_ROOT/output/$RUN_ID/`
   - Run helper scripts: `$RUN_ROOT/scripts/$RUN_ID/`
2. Extract NicheCompass spatial communities (niches), per-community cellular compositions (`CellTypeComposition` with Cell Ontology IDs, proportions, mean cells per donor, and primary spatial neighbours), and gene programmes (`prior_masked_genes` + `de_novo_addon_genes`).
3. **Compute the Spatial Statistics Before Any Literature Search**: Compile and seal the spatial specification with SHA-256 and execute `run_spatial_tier` against the real cohort (never run on declared statistics alone).
   ```bash
   python3 -m nichecompass_agent.main spatial-test \
       --fixture $RUN_ROOT/data/$RUN_ID/fixture.json \
       --cohort $RUN_ROOT/data/cohorts/cohort.npz \
       --output-dir $RUN_ROOT/output/$RUN_ID/<programme_slug>
   ```
   Segmentation spillover, z-plane overlap, and ambient background are assumed corrected upstream unless the data are known to be raw (`--test-spillover`).
4. **Spatial Characterisation (Not Hard Elimination)**: Record every programme's computed spatial status (`CONTACT_SUPPORTED`, `WEAK_CONTACT`, `COMPOSITION_CONFOUNDED_WITH_INTRINSIC_SIGNAL`, or `COMPOSITION_CONFOUNDED`) inside `stage1_spatial_triage_summary.json`. Prioritise `CONTACT_SUPPORTED` and high-interest progression/de novo programmes for full 4-subagent deep research, whilst retaining composition-confounded or cell-intrinsic programmes so they can contribute to multi-programme hypotheses or appear transparently in Tier 3 (`T3H#`) with explicit spatial caveats rather than vanishing silently.

### Step 2: Two-Phase Audited Multi-Agentic Research (Hypothesis Building & Risk Profiling)
For each deeply researched gene programme, launch **4 isolated subagents** (recording `conversation_id`, `delegation_contract`, `queries_executed`, and verified/rejected claim counts into `agent_audit_trail`):

- **Phase A (3 Parallel Isolated Main-Research Subagents)**:
  1. **Literature Researcher**: Era-stratified, indication-anchored 3-round deep search covering the niche community, sender-signal-receiver axis, and every de novo add-on and prior downstream gene, returning `retrieval_depth`, exact `verbatim_quote`, `source_passage`, and PMID/DOI.
  2. **Causal & Tractability Researcher**: Directed causal signalling (SIGNOR 4.0, commercial OmniPath, Reactome) with `PRIOR_RECOVERY` flagging, plus Open Targets Platform v4 modality tractability and clinical precedence **as hypothesis-building evidence (not a filter)**.
  3. **Orthogonal Programme-as-Unit Researcher**: Module-level corroboration across published single-cell/spatial atlases plus HPA v25.1 (CC BY 4.0) / CPTAC proteogenomics with asymmetric non-veto weighting for secreted paracrine ligands.
- **Phase B (Claim-Linked Stress-Test & Clinical Precedent Sweep)**:
  4. **Adversarial Stress-Test Researcher**: Audits Phase A claims for translational, safety, polarity, competing-ligand, cellular-attribution, and bioinformatics/panel weaknesses alongside **ClinicalTrials.gov API v2** screening. Every finding populates `targeted_weak_claims`, a verified verbatim quote, and a concrete `suggested_revision` / de-risking experiment. These findings populate **Weak Spots** and inform priority tiering (`T1` / `T2` / `T3`) rather than discarding the hypothesis.

### Step 3: Deterministic Verification, Retraction Gate & Per-Programme Audited Dossiers
1. Save each programme's verified evidence bundle to `$RUN_ROOT/output/$RUN_ID/<programme_slug>/deep_research_bundle.json`.
2. Run `run_from_research_bundle(..., output_dir='$RUN_ROOT/output/$RUN_ID/<programme_slug>', run_live_integrity_checks=True, fdr_ledger_path='$RUN_ROOT/output/$RUN_ID/online_fdr_ledger.json')` to enforce verbatim-quote verification, live PubMed/Crossref retraction and preprint deduplication, snippet-only blocking, BioRender SVG/PNG rendering, shared LORD online-FDR tracking, and RO-Crate 1.3 provenance.
3. Confirm `spatial_provenance.kind == COMPUTED`, `unverified_quotes_rejected == 0`, `retracted_sources_blocked == []`, and `snippet_only_claims_blocked == 0`.

### Step 4: Non-Filtering Multi-Programme Tiered Target Hypothesis Synthesis (`T1H1`, `T2H1`, `T3H1`)
1. Author `$RUN_ROOT/output/$RUN_ID/hypothesis_blueprints.json` (`list[TargetHypothesisBlueprint]`) synthesising **all distinct mechanistic target hypotheses** that can be constructed from the analysed gene programmes:
   - Combine **multiple converging gene programmes** into a single hypothesis where appropriate, OR keep **single-programme hypotheses** distinct.
   - Explicitly specify for each hypothesis its **NicheCompass spatial community (niche)** and **involved cells within that community** (`involved_sender_cells`, `involved_receiver_cells`, `co_involved_cells`), plus `target_genes`, `proposed_modality_direction`, and any refined target-level Strong/Weak Spots.
2. Execute `build_tiered_hypothesis_portfolio(...)` from `nichecompass_agent.skill_runner` with `include_unmapped_dossiers=True` (guaranteeing zero silent filtering):
   ```python
   from nichecompass_agent.skill_runner import build_tiered_hypothesis_portfolio, resolve_agent_workspace_dir
   out_dir = resolve_agent_workspace_dir("gemini", "output", "<run_id>")
   portfolio, paths = build_tiered_hypothesis_portfolio(
       portfolio_id="<run_id>_portfolio",
       dataset_label="<Human-Readable Dataset & Indication>",
       fixture_paths=[...],
       dossier_paths=[...],
       output_dir=out_dir,
       blueprints_path=out_dir / "hypothesis_blueprints.json",
       stage1_additional_fixture_paths=[...],
       fdr_ledger_path=out_dir / "online_fdr_ledger.json",
       stage1_triage_path=out_dir / "stage1_spatial_triage_summary.json",
       include_unmapped_dossiers=True,
   )
   ```
   This deterministically assigns sequential priority IDs (**`T1H1`, `T1H2`, ..., `T2H1`, `T2H2`, ..., `T3H1`, `T3H2`, ...**), builds the **Spatial Community -> Involved Cells -> Hypotheses** map, and writes `hypothesis_portfolio.json`, `hypothesis_portfolio.md`, and `hypothesis_portfolio_explorer.html` inside `$RUN_ROOT/output/$RUN_ID/`.

### Step 5: Publish Visualisation-First Tiered Explorer Directly Inside Antigravity
Follow the `generative_ui` skill to publish the standalone, theme-adaptive HTML Artifact (`UserFacing: true`, `RequestFeedback: false`) alongside the workspace copy in `$RUN_ROOT/output/$RUN_ID/hypothesis_portfolio_explorer.html`:
- **Upfront Inventory Banner**: Prominently states total assembled target hypotheses (`Total: N | Tier 1 (T1H#): X | Tier 2 (T2H#): Y | Tier 3 (T3H#): Z | 0 Filtered Out`).
- **Tab 1 — Community-Cell-Hypothesis SVG Map & Inventory Table**: Visualises every NicheCompass spatial community, its involved sender/receiver/context cells (with `%` shares), contributing gene programme(s), and clickable `T1H1`..`T3H#` nodes.
- **Tab 2 — Active Hypothesis Profile (`T#H#`)**: Community composition bar + cellular architecture table, embedded BioRender mechanism SVG(s), non-filtering evidence pillars, and side-by-side verified **Strong Spots** vs **Weak Spots & De-Risking Experiments**.
- **Tab 3 — Cross-Hypothesis Evidence Pillars Comparison**: Side-by-side comparison of spatial status, literature depth, Open Targets v4 tractability, clinical trials/safety, and bioinformatics caveats across all hypotheses.
- **Tab 4 — Stage 1 Spatial Landscape & Governance Audit**: Complete Stage 1 spatial triage table, shared LORD online-FDR ledger, and live integrity/retraction/commercial-licence compliance summary.
- In the final chat reply, state clearly how many target hypotheses were assembled across each tier (`T1H1`..`T3H#`), highlight the niche communities and involved cells for the top hypotheses, embed the Stage 5 Complete `pipeline_live_status.html` DAG, and provide clickable `file://` links to the Explorer and portfolio files under `$RUN_ROOT/output/$RUN_ID/`.
