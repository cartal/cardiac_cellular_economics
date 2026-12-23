# Development Tracker: NicheCompass Mechanistic Target Discovery

This document is the living engineering ledger for the project, tracking what is **built and verified** versus what remains **missing or deferred** until API credentials, commercial licences, or in-VPC infrastructure are provisioned.

## Stage Status Overview

| Stage | Scope | Status | Verification |
| --- | --- | --- | --- |
| Foundation | Repo layout, reproducible `env/` (`uv` + Conda/Mamba), Pydantic v2 schemas, SHA-256 pre-registration, commercial licence guardrails, LangGraph + SQLite checkpointer, BioRender SVG/PNG, self-contained HTML report | Built & Verified | 21 / 21 `pytest` tests passing |
| Stage 1 | Deep Research Swarm: pluggable Gemini/rubric relevance scorer (`llm_adapter.py`), indication-anchored 3-round search, Europe PMC Open Access full-text XML reader, OpenAlex + Europe PMC citation snowballing, indication-aware adversary, deterministic verbatim verifier | Built & Verified (Prototype Mode) | Live run verified (`PMID:43105783`, `PPR1329520`, `PMID:42454487`, 0 unverified quotes) |
| Stage 2 | Live Orthogonal Programme-as-Unit Evaluators: live HPA v25.1 per-gene JSON (14/14 genes corroborated, NC subsets stripped), live Open Targets GraphQL, live OmniPath (`license=commercial`), two-step Rummagene/RummaGEO GraphQL, SigCom LINCS client, HumanBase client | Built & Partially Live | Live HPA (14/14), Open Targets, OmniPath verified; see missing notes below |
| Stage 3 | Provenance & Phase 2 Harness: Workflow Run RO-Crate 1.3 (`ro-crate-metadata.json`), LORD-style Online-FDR / e-value ledger (`online_fdr_ledger.json`), CZ CELLxGENE Census + `pyUCell`/`decoupler-py` scoring harness (`viper` blocked, `license=commercial`) | Built & Verified (Harness Ready) | RO-Crate + Online-FDR verified live; Census awaits `spatial` env provisioning |

---

## Detailed Inventory: Built vs Missing

### Built and Verified Right Now
- **Core Pipeline & Orchestration**:
  - `src/nichecompass_agent/schemas.py`: Strict Pydantic v2 models + tamper-evident SHA-256 `PreRegisteredTestSpec`.
  - `src/nichecompass_agent/ingestion.py`: Fixture loader, SDC airlock check, live EMBL-EBI OLS4 normalisation (with deprecated/obsolete term detection).
  - `src/nichecompass_agent/mechanism_compiler.py`: Compiles `DirectedMechanismQuadruple` and seals pre-registration hash.
  - `src/nichecompass_agent/orchestrator.py`: LangGraph `StateGraph` with persistent SQLite checkpointer and conditional `REVISE` loop (capped at 2 cycles).
  - `src/nichecompass_agent/adjudicator.py`: Rule-bound `PROMOTE` / `REVISE` / `KILL` engine emitting strict `Niche -> Cell Types -> Gene Programmes -> Genes` dossiers.
- **Stage 1 (Research Swarm)**:
  - `src/nichecompass_agent/clients/llm_adapter.py`: Pluggable Gemini + deterministic organ/disease/cell-type/de-novo relevance rubric.
  - `src/nichecompass_agent/research_swarm/literature_agent.py`: 3-round async search across Europe PMC (abstracts + Open Access `fullTextXML` Results/Discussion mining), PubMed E-utilities, PubTator3, bioRxiv, and OpenAlex + Europe PMC citation snowballing.
  - `src/nichecompass_agent/research_swarm/causal_agent.py`: SIGNOR 4.0, OmniPath (`license=commercial`), Open Targets Platform GraphQL, `PRIOR_RECOVERY` tagging.
  - `src/nichecompass_agent/research_swarm/adversary_agent.py`: Indication-anchored falsification queries (`FATAL`, `MAJOR`, `MINOR`).
  - `src/nichecompass_agent/research_swarm/verifier.py`: Deterministic verbatim-quote substring verifier.
- **Stage 2 (Orthogonal Evaluation)**:
  - `src/nichecompass_agent/orthogonal_evaluator.py`: Live HPA v25.1 per-gene JSON (commercial-filtered), two-step Rummagene/RummaGEO GraphQL, SigCom LINCS REST, HumanBase tissue network, asymmetric protein weighting.
- **Stage 3 (Provenance, Online-FDR & Phase 2 Harness)**:
  - `src/nichecompass_agent/compliance/provenance.py`: Workflow Run RO-Crate 1.3 (`output/ro-crate-metadata.json`) with SHA-256 digests of all inputs and artefacts.
  - `src/nichecompass_agent/compliance/online_fdr.py`: Persistent LORD-style online-FDR & e-value wealth ledger (`output/online_fdr_ledger.json`).
  - `src/nichecompass_agent/spatial_atlas_scorer.py`: Phase 2 CZ CELLxGENE Census + `pyUCell` / `decoupler-py` harness with hardcoded `viper` block.
- **Spatial Statistics Executor (`src/nichecompass_agent/spatial/`)**:
  - `simulate.py`: Deterministic toy Xenium-like cohort (21,600 cells, 12 donors, 199 genes) with whole-cell and nucleus-only matrices, the real SPP1 programme and a composition-only decoy.
  - `spec.py`: `SpatialTestSpec`, sealed with a canonical SHA-256 digest; `assert_sealed` refuses an unsealed or post-hoc edited specification.
  - `compiler.py`: Seals the specification from the programme schema alone, before the cohort is opened, and removes the ligand and its receptors from the outcome signature.
  - `executor.py`: Donor-matched contact contrasts with a donor-and-density-stratified permutation null, a Dirichlet-multinomial composition audit against a pre-registered reference cell type, Moran's I and the progression association. The cell-type-composition confound is the hard gate.
  - Segmentation spillover stays out of scope by design: imaging artefacts are the user's to correct upstream, as `docs/architecture.md` states. `SpatialTestSpec.test_segmentation_spillover` is `False` by default and nothing gates on it; set it only when running on raw data.
  - `bridge.py` / `pipeline.py`: `SpatialEvidenceProvenance` stamping and the end-to-end tier, exposed as the `simulate-cohort` and `spatial-test` CLI commands.
  - Calibration: the real SPP1 programme is `SUPPORTED` with every gate passed; the composition-only decoy is `REFUTED`.
- **Reporting & Reproducibility**:
  - `src/nichecompass_agent/figure_generator.py`: BioRender-style flat vector `.svg` and 300 DPI `.png`.
  - `src/nichecompass_agent/report_generator.py`: Self-contained interactive HTML report (`output/report.html`) with inline SVG.
  - `env/`: Reproducible `uv` and Conda/Mamba manifests (`agent`, `spatial`, `literature`), `setup_envs.sh`, and `load_env.sh`.

### Missing / Deferred (Requires API Keys, Licences, or Phase 2 Infrastructure)
1. **Live Gemini / PydanticAI LLM Reasoning (`GEMINI_API_KEY`)**:
   - Currently running in deterministic rubric prototype mode because `env/.env` has no `GEMINI_API_KEY`.
   - Adding a key enables full LLM-driven paper reading, deep multi-round query synthesis, and nuanced adversarial reasoning.
2. **Ma'ayan Lab Live Enrichment Schema & Commercial Clearance**:
   - Rummagene/RummaGEO GraphQL overlap queries and SigCom LINCS / HumanBase endpoints require live schema alignment/tuning and institutional MSIP commercial licence clearance before production pharma fan-out.
3. **PaxDb 6.0 Local Flat-File Cache**:
   - PaxDb 6.0 (CC BY 4.0) is best served from a local downloaded tissue-abundance TSV cache rather than live web scraping; marked `DEFERRED_TO_LOCAL_FLATFILE_CACHE` in live mode.
4. **Phase 2 Spatial Environment & Local Atlas Scoring**:
   - Run `./env/setup_envs.sh spatial && source env/load_env.sh spatial` to activate live CZ CELLxGENE Census TileDB-SOMA slicing, `pyUCell`, `decoupler-py`, and `ACRO` SDC checks.
5. **A Real Spatial Dataset**:
   - The executor runs on a simulated cohort because neither the `nichecompass` nor the `nichecompass-reproducibility` repository ships a downloadable toy spatial object; the reproducibility repo carries an SRTsim simulation recipe in R and gene-programme TSVs, but no `.h5ad`. `ToyCohort.to_anndata()` exists so a real AnnData can be substituted without touching the executor.
   - The optional decontamination arm is a crude neighbour-subtraction stand-in, used only when `test_segmentation_spillover` is set. It is not a substitute for a real upstream step such as SPLIT, CellDot or ResolVI, which is where the architecture puts that work.
6. **In-VPC Enterprise Deployment Layers**:
   - AWS Bedrock PrivateLink / Gemini Enterprise ZDR, self-hosted licence-filtered INDRA CoGEx Neo4j, self-hosted `paper-qa` + OpenScholar-8B over licensed PDF archives, and upstream GPU spatial decontamination gates (ResolVI, SPLIT, Ovrlpy, Niche-DE).
