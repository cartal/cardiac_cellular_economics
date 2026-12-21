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
7. `figure_generator.py`: Programmatic BioRender-style SVG and 300 DPI PNG mechanism visualiser.
8. `orchestrator.py`: LangGraph state machine with persistent SQLite checkpointing.

## Simplifying Scope Assumption
Imaging-based single-cell spatial artefacts (segmentation spillover, 3D z-plane overlap, and ambient background) are assumed to be resolved upstream prior to ingestion.
