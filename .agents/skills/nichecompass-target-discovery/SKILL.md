---
name: nichecompass-target-discovery
description: >-
  Falsifiable Tier 2 multi-agentic workflow that turns a NicheCompass spatial
  gene programme JSON fixture into a mechanistically grounded, audited target
  hypothesis dossier, a BioRender-style vector mechanistic figure (SVG + 300
  DPI PNG), and a visualisation-first interactive HTML Target Hypothesis
  Explorer rendered directly inside Antigravity. Enforces executable worker
  contracts, deterministic retraction and preprint-deduplication gates,
  snippet-only blocking, ClinicalTrials.gov v2 screening, RO-Crate 1.3
  provenance, and online-FDR control with zero external API keys.
---

# NicheCompass Spatial Target Discovery Skill (Tier 2 Audited Architecture)

Use this skill whenever the user supplies a NicheCompass spatial gene programme JSON fixture (such as `data/toy_nichecompass_fixture.json`) and requires a reproducible, audited, falsifiable target hypothesis dossier and interactive visual explorer.

## Mandatory Standards
1. **British Academic English**: Write all prose, labels, and reports in formal British Academic English without em dashes. Avoid colloquial or aggressive adjudication terms such as "kill"; use measured scholarly verdicts (`PROMOTE`, `REVISE`, `REJECT`) and severity levels (`CRITICAL`, `MAJOR`, `MINOR`). Reserve "fatal" strictly for quoting or reporting documented clinical mortality.
2. **Visualisation-First Design**: Prioritise quantitative SVG figures, diagrams, heatmaps, and matrices over static text boxes. Every analytical dimension (mechanistic pathway, decoder weights and tractability, gene-by-atlas heatmap, adversarial risk matrix, weak-evidence cross-examination graph, and multi-agent governance gates) must be rendered as an interactive figure with click-to-inspect verified verbatim citations.
3. **Strict Hierarchy & Non-Circularity**: Never emit a flat ranked gene list. Preserve `Niche -> Cell Types in Niche -> Gene Programmes -> Genes`. Separate `PRIOR_MASKED` genes (OmniPath/NicheNet) from `DE_NOVO_UNMASKED` add-on genes, tagging OmniPath/NicheNet overlap strictly as `PRIOR_RECOVERY`.
4. **Tier 2 Integrity & Reproducibility Gates**:
   - **No multi-agent debate or majority voting**: Use centralised orchestrator-worker topology with isolated workers and a rule-bound blinded adjudicator.
   - **Executable Worker Delegation Contracts**: Every subagent receives an explicit scope, allowed/excluded source partition, call cap, and era-stratified retrieval directive (countering the Matthew Effect so recent 2024 to 2026 spatial studies and negative replications are not buried by older reviews).
   - **Hard Block on Snippet-Only Citations ("Retrieved but Not Read")**: Tag every claim with `retrieval_depth` (`full_text_xml`, `abstract`, `registry_record`, `snippet_only`); `snippet_only` claims are automatically blocked from supporting promotion.
   - **Deterministic Retraction & Preprint-Lineage Gate**: Screen all cited PMIDs/DOIs via PubMed and Crossref (`compliance/integrity_gate.py`) and collapse preprint-to-journal duplicates so no study is counted twice.
   - **Mandatory Tier 2 Depth Floors (Enforced by `adjudicator.py`)**: A programme is deterministically blocked from `PROMOTE` (and forced to `REVISE`) unless it achieves at least **6 unique primary literature sources**, **>= 75% de novo gene coverage**, **>= 4 verified adversarial challenges** across clinical safety/efficacy, competing ligands, cellular attribution, and spatial/functional contradiction, and **>= 1 `full_text_xml` primary source**.
   - **Strict 1-Programme-Per-4-Subagents Isolation**: Never cram multiple gene programmes into one Tier 2 subagent. For large batches (> 3 programmes, e.g. 25 programmes), execute a **Two-Stage Funnel**: fast Tier 1 triage across the full batch to shortlist the top 3 to 5 candidates, followed by **4 dedicated subagents per single shortlisted programme** for Tier 2 promotion.
   - **Commercial Licence Hygiene**: Exclude SemMedDB, Enrichr, ARCHS4, KEGG, COSMIC, OncoKB, DisGeNET, Human Cytokine Dictionary (CC BY-NC 4.0), and `decoupler.viper`. Hardcode `license=commercial` on OmniPath and strip non-commercial HPA third-party subsets.

## Execution Procedure

### Step 0: Auto-Open Reproducible Real-Time Pipeline Visualiser Inline in Chat
**Strict UI Reproducibility Mandate**: NEVER hand-write ad-hoc HTML, cards, or progress bars for `pipeline_live_status.html`. Always generate its HTML deterministically via `nichecompass_agent.ui_templates.render_live_pipeline_dag_html(PipelineLiveStatus(...))` so every run across every chat renders the exact same canonical 5-stage, 12-node SVG DAG:
```bash
source env/load_env.sh agent
python3 -c "from nichecompass_agent.ui_templates import PipelineLiveStatus, render_live_pipeline_dag_html; print(render_live_pipeline_dag_html(PipelineLiveStatus(programme_label='MY_PROGRAMME', current_stage=1, stage_subtitle='Stage 1: Ingesting fixture and sealing SHA-256 spec...')))"
```
Write that exact returned HTML string to `<artifact_dir>/pipeline_live_status.html` using `write_file` (`UserFacing: true`, `RequestFeedback: false`) and **immediately embed it inline in chat via `<agent-embed src="file:///<artifact_dir>/pipeline_live_status.html"></agent-embed>`**. Re-render from `render_live_pipeline_dag_html(...)` and re-embed at each phase transition (Stage 1 -> Stage 2 Phase A -> Stage 3 Phase B -> Stage 4 Integrity/Adjudication -> Stage 5 Complete) alongside `update_steps`.

### Step 1: Inspect Fixture & Seal Pre-Registration
Read the NicheCompass JSON fixture and confirm niche metadata, EFO/MONDO indication, cellular composition, `prior_masked_genes`, and `de_novo_addon_genes`. Update `pipeline_live_status.html` to mark Ingestion, OLS4 Normalisation, and SHA-256 Pre-Registration as `DONE` and Phase A subagents as `RUNNING`.

### Step 1b: Compute the Spatial Statistics Before Any Literature Search
The fixture's `aggregate_statistics` block is an input field, not a measurement. Never run the research tiers on declared values: compile the sealed spatial specification, run the executor, and use the fixture it writes from here on.

```bash
python3 -m nichecompass_agent.main simulate-cohort --out data/cohorts/toy_cohort.npz
python3 -m nichecompass_agent.main spatial-test \
    --fixture data/toy_nichecompass_fixture.json \
    --cohort data/cohorts/toy_cohort.npz \
    --output-dir <artifact_dir>
```

Substitute a real cohort for the simulated one whenever there is one. Segmentation spillover, z-plane overlap and ambient background are assumed to have been corrected upstream, before ingestion: do not re-derive them, and do not turn on `test_segmentation_spillover` unless the data is known to be raw. The specification is sealed with a SHA-256 digest before the cohort is opened, so never edit a threshold after seeing a result: `assert_sealed` will refuse the run, and that refusal is the point. If the spatial verdict is `REFUTED`, report that and stop. Do not spend research-subagent calls arguing for a programme whose composition gate has already failed.

Every later step runs on `<artifact_dir>/fixture_with_computed_statistics.json`, whose statistics carry `spatial_provenance.kind = COMPUTED`.

### Step 2: Two-Phase Audited Multi-Agentic Cross-Examination
Record every subagent's `conversation_id`, `delegation_contract`, `queries_executed`, and verified/rejected claim counts into `agent_audit_trail`:

- **Phase A (3 Parallel Isolated Main-Research Subagents)**:
  1. **Literature Researcher**: Era-stratified, indication-anchored 3-round deep search covering the sender-signal-receiver axis and every de novo add-on and prior downstream gene, returning `retrieval_depth`, exact `verbatim_quote`, `source_passage`, and PMID/DOI.
  2. **Causal & Tractability Researcher**: Directed causal signalling (SIGNOR 4.0, commercial OmniPath, Reactome) with `PRIOR_RECOVERY` flagging, plus Open Targets Platform modality tractability and clinical precedence.
  3. **Orthogonal Programme-as-Unit Researcher**: Module-level corroboration across published single-cell/spatial atlases plus HPA v25.1 (CC BY 4.0) / CPTAC proteogenomics with asymmetric non-veto weighting for secreted paracrine ligands.
- **Phase B (Claim-Linked Adversarial Cross-Examination & Unpublished Trial Sweep)**:
  4. **Adversarial Stress-Test Researcher**: Receives the Phase A claims and explicitly audits them for methodological weaknesses (clinical safety blind spots, in vitro to clinical gaps, uncontrolled upstream collinearity, observational sender misattribution, or opposite functional direction) alongside **ClinicalTrials.gov API v2** terminated/withdrawn trial screening. Every `AdversarialChallenge` (`CRITICAL` / `MAJOR` / `MINOR`) must populate `targeted_weak_claims` linking directly to the weak Phase A claim ID(s) and PMID(s) it critiques, with a verified verbatim quote and recommended counter-experiment.

### Step 3: Deterministic Verification, Retraction Gate, Adjudication & RO-Crate Bundling
1. Save the combined JSON evidence (including `agent_audit_trail` and `targeted_weak_claims`) to `output/deep_research_bundle.json`.
2. Run the deterministic Python verifier, retraction/deduplication/snippet integrity gate, ClinicalTrials.gov v2 check, rule-bound adjudicator, online-FDR ledger, `agent_audit_trail.json`, `integrity_audit.json`, RO-Crate 1.3 bundler, and BioRender SVG/PNG renderer:
   ```bash
   source env/load_env.sh agent
   python3 -c "from nichecompass_agent.skill_runner import run_from_research_bundle; d, p = run_from_research_bundle('output/fixture_with_computed_statistics.json', 'output/deep_research_bundle.json', 'output', run_live_integrity_checks=True); print(d.overall_verdict, p['integrity_audit'], p['ro_crate_metadata'])"
   ```
3. Confirm the dossier's evidence passage names the computed spatial provenance rather than declared values, and that `unverified_quotes_rejected == 0`, `retracted_sources_blocked == []`, and `snippet_only_claims_blocked == 0` (or inspect and resolve any flagged records).

### Step 4: Publish Visualisation-First Explorer Directly Inside Antigravity
Follow the `generative_ui` skill to publish a standalone, theme-adaptive HTML Artifact (`UserFacing: true`, `RequestFeedback: false`) featuring:
- **Fig 1**: BioRender-style Mechanistic Pathway SVG (**for batch/portfolio runs, you MUST inline-embed the generated `mechanism_figure.svg` of EVERY `PROMOTE` programme inside a dedicated interactive gallery tab with unique SVG marker IDs so no promoted mechanism figure is ever omitted**).
- **Fig 2**: Interactive Target Decoder Weight, Provenance & Tractability SVG Lollipop Chart
- **Fig 3**: Interactive Gene-by-Atlas Orthogonal Corroboration SVG Heatmap Matrix
- **Fig 4**: Interactive 2D Adversarial Risk Matrix + Cross-Examination Weak-Evidence Linkage Graph
- **Fig 5**: Multi-Agent Execution & Verification Trace + Governance, Retraction, Deduplication & RO-Crate Provenance Gates
