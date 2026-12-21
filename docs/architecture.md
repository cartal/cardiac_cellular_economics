# Architecture Overview: Falsifiable NicheCompass Spatial Target Discovery

## Core Mechanistic Unit
Every hypothesis is represented as a directed, cell-type-resolved quadruple:

`Sender Cell Type -> Mediating Signal (Ligand/Receptor) -> Receiver Cell Type -> Activated Downstream Gene Programme`

## Hierarchical Deliverable
The workflow emits a strict four-level hierarchy rather than a flat ranked gene list:

`Niche -> Cell Types in Niche -> Gene Programmes -> Genes`

Every node carries:
1. A literature claim anchored to a deterministically verified verbatim quote (`verified_substring: true`).
2. An adjudicated verdict (`PROMOTE`, `REVISE`, or `KILL`) with a recorded rationale.

## Pipeline Modules (`src/nichecompass_agent/`)
1. `schemas.py`: Strict Pydantic v2 data contracts and canonical SHA-256 hashing for `PreRegisteredTestSpec`.
2. `ingestion.py`: Loads NicheCompass fixtures, normalises EFO/MONDO identifiers via EMBL-EBI OLS4, and separates `prior_masked_genes` from `de_novo_addon_genes` to prevent circular prior validation.
3. `mechanism_compiler.py`: Compiles candidate `DirectedMechanismQuadruple` hypotheses and seals the pre-registered SHA-256 test specification before external search begins.
4. `research_swarm/`: Parallel asynchronous sub-agents:
   - `literature_agent.py`: Three-round Undermind-style search over PubMed, Europe PMC, bioRxiv/medRxiv, and PubTator3.
   - `causal_agent.py`: SIGNOR 4.0, OmniPath (`license=commercial`), and Open Targets Platform GraphQL with `PRIOR_RECOVERY` tagging.
   - `adversary_agent.py`: Targeted falsification searches producing `AdversarialChallenge` objects (`FATAL`, `MAJOR`, `MINOR`).
   - `verifier.py`: Deterministic Python substring check rejecting paraphrased or hallucinated quotes.
5. `orthogonal_evaluator.py`: Programme-as-unit evaluation across Rummagene, RummaGEO, L2S2 / SigCom LINCS, HumanBase, Human Protein Atlas (commercial-safe subsets), and PaxDb, with asymmetric protein weighting.
6. `adjudicator.py`: Rule-bound Promote/Revise/Kill engine resistant to conversational sycophancy (revision loop capped at two cycles).
7. `spatial/`: The spatial statistics executor, which computes the numbers the adjudicator gates on instead of accepting them as input:
   - `simulate.py`: A deterministic toy Xenium-like cohort (21,600 cells, 12 donors, 199 genes) carrying the real SPP1 programme and a composition-only decoy, with a whole-cell matrix that includes transcript spillover and a clean nucleus-only matrix beside it.
   - `spec.py`: `SpatialTestSpec`, the typed and SHA-256-sealed pre-registration of the test, with `assert_sealed` refusing any specification edited after sealing.
   - `compiler.py`: Builds and seals that specification from the programme schema alone. It never sees the cohort, and it removes the ligand and its receptors from the outcome signature so the test cannot score its own prior.
   - `executor.py`: Matched contact contrasts, a donor-and-density-stratified permutation null, the segmentation-spillover arms, the Dirichlet-multinomial composition audit, Moran's I and the progression association.
   - `bridge.py` and `pipeline.py`: Stamp the computed values into `AggregateStatistics` with a `SpatialEvidenceProvenance` record, and run the whole tier end to end.
8. `figure_generator.py`: Programmatic SVG and 300 DPI PNG mechanism visualiser.
9. `orchestrator.py`: LangGraph state machine with persistent SQLite checkpointing.

## Spatial Artefacts Are Tested, Not Assumed Away
Segmentation spillover and the cell-type-composition confound are the two ways a spatial programme most often turns out to be an artefact, so neither is assumed to have been resolved upstream. Both are first-class gates computed inside the pipeline.

Segmentation spillover is tested on three matrices: the whole-cell counts, a nucleus-only matrix, and a neighbour-subtracted matrix standing in for a decontamination step such as SPLIT or CellDot. The gate asks how much of the contact effect survives decontamination, and fails the programme when too little does.

The composition confound is tested with a Dirichlet-multinomial model of cell-type proportions against a pre-registered reference cell type, and with a within-cell-type matched contrast. The gate asks whether the receiver's own state changes once composition is conditioned on, rather than whether the niche-level score rises.

Both gates run against a `SpatialTestSpec` sealed before the cohort is opened, and both appear in the dossier through `SpatialEvidenceProvenance`, which records the data digest, the specification digest and every gate's outcome. A fixture whose statistics were hand-written is marked `DECLARED`, and the adjudicator says so in the evidence passage rather than treating the numbers as computed.

Ambient background and 3D z-plane overlap are still out of scope.

## Statistical Choices
The pseudobulk-level choices follow the single-cell best practices book (https://www.sc-best-practices.org/): aggregation to pseudobulk samples rather than per-cell tests, floors of 10 cells and 1,000 counts per sample, per-cell-type gene filtering, and a compositional model with an explicit reference cell type rather than a test on raw proportions. The contact radius is 30 um, conservative against the 69 um mean interaction length NCEM reports. The permutation null is stratified by donor and by local cell density, so a difference in how crowded contact and control neighbourhoods are cannot produce the effect on its own.
