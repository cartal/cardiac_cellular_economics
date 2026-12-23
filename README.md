# NicheCompass Mechanistic Target Discovery Agent

A modular, falsifiable Python multi-agentic workflow that transforms NicheCompass spatial gene programmes into mechanistically grounded target hypothesis dossiers and publication-grade, BioRender-style vector mechanism figures.

## Repository Structure

```text
.
├── configs/
│   └── licence_policy.yaml          # Commercial licence allowlist and blocklist
├── data/
│   ├── raw/                         # Local spatial inputs (ignored by git)
│   ├── cohorts/                     # Simulated toy cohorts (ignored by git)
│   └── toy_nichecompass_fixture.json # Self-contained Xenium breast cancer fixture
├── docs/
│   └── architecture.md              # Architecture and governance summary
├── env/
│   ├── README.md                    # Environment provisioning and loading guide
│   ├── .env.example                 # Environment variable template
│   ├── agent-core.yml               # Conda/Mamba spec: core agentic workflow
│   ├── spatial-bio.yml              # Conda/Mamba spec: scverse, Census, ACRO
│   ├── literature-rag.yml           # Conda/Mamba spec: self-hosted paper-qa/Docling
│   ├── requirements-agent.txt       # uv/pip requirements for agent environment
│   ├── requirements-spatial.txt     # uv/pip requirements for spatial environment
│   ├── requirements-literature.txt  # uv/pip requirements for literature environment
│   ├── setup_envs.sh                # Reproducible environment provisioning script
│   └── load_env.sh                  # Sourceable environment and .env loader
├── output/                          # Generated dossiers and SVG/PNG figures
├── src/
│   └── nichecompass_agent/
│       ├── main.py                  # CLI entry point
│       ├── schemas.py               # Strict Pydantic v2 schemas and SHA-256 hashing
│       ├── ingestion.py             # Fixture loader, OLS4 normalisation, prior tagging
│       ├── mechanism_compiler.py    # Quadruple compiler and pre-registration sealer
│       ├── orthogonal_evaluator.py  # Programme-as-unit transcriptomic/proteomic checks
│       ├── adjudicator.py           # Rule-bound Promote/Revise/Kill engine
│       ├── theme.py                 # The figure and report palette, single-sourced
│       ├── figure_generator.py      # Flat-vector SVG and 300 DPI PNG visualiser
│       ├── spatial/
│       │   ├── simulate.py          # Deterministic toy Xenium-like cohort with a decoy
│       │   ├── spec.py              # Sealed, SHA-256 hashed SpatialTestSpec
│       │   ├── compiler.py          # Seals the spec before the cohort is opened
│       │   ├── executor.py          # Contact contrasts and the composition gate
│       │   ├── bridge.py            # Stamps computed values with their provenance
│       │   └── pipeline.py          # The spatial tier, end to end
│       ├── orchestrator.py          # LangGraph state graph with SQLite checkpointing
│       ├── research_swarm/
│       │   ├── literature_agent.py  # 3-round deep search (PubMed/EPMC/bioRxiv/PubTator3)
│       │   ├── causal_agent.py      # SIGNOR 4.0, OmniPath (commercial), Open Targets
│       │   ├── adversary_agent.py   # Targeted falsification and counter-evidence agent
│       │   └── verifier.py          # Deterministic verbatim-quote substring verifier
│       ├── clients/                 # Typed REST, GraphQL, and FastMCP wrappers
│       └── compliance/              # Licence guardrails, SDC airlock, W3C PROV helpers
├── tests/
│   ├── unit/
│   └── integration/
├── .env.example
├── .gitignore
├── LICENSE
└── pyproject.toml
```

## Getting Started

1. Configure your environment variables:
   ```bash
   cp env/.env.example env/.env
   ```

2. Provision the reproducible environments from `env/`:
   ```bash
   ./env/setup_envs.sh agent
   # Optional: provision spatial and literature environments as well
   ./env/setup_envs.sh all
   ```

3. Load an environment into your current shell:
   ```bash
   source env/load_env.sh agent
   ```

See [env/README.md](env/README.md) for full details on switching between `agent`, `spatial`, and `literature` environments or using Conda/Mamba backends.


## The Spatial Tier

Every number that decided a verdict used to be a hand-written field in the input fixture, including the compositional audit the adjudicator gates on. The `spatial/` package computes them instead.

Simulate a cohort, run the sealed spatial test, then run the rest of the pipeline on the fixture it writes:

```bash
python -m nichecompass_agent.main simulate-cohort --out data/cohorts/toy_cohort.npz

python -m nichecompass_agent.main spatial-test \
    --fixture data/toy_nichecompass_fixture.json \
    --cohort data/cohorts/toy_cohort.npz \
    --output-dir output/spp1

python -m nichecompass_agent.main run \
    --fixture output/spp1/fixture_with_computed_statistics.json \
    --output-dir output/spp1 --offline
```

The cohort is 21,600 cells across 12 donors and 199 genes. It holds two programmes: the real SPP1 axis from macrophages onto myofibroblast CAFs, and a decoy whose niche-level rise is pure cell-type composition. On the default settings the real programme comes out `SUPPORTED` with every gate passed, and the decoy comes out `REFUTED`. A battery that cannot separate the two is decoration, so that separation is asserted in `tests/integration/test_spatial_executor.py`.

Segmentation spillover, 3D z-plane overlap and ambient background are the user's to correct upstream, before ingestion, as `docs/architecture.md` has always said. The skill trusts that correction: `SpatialTestSpec.test_segmentation_spillover` is off by default, the provenance records `spillover_tested: false`, and nothing gates on it. Setting it to `True` adds a nucleus-only arm and a neighbour-subtracted arm, for the case where someone runs on raw data; the cohort simulator carries a nucleus-only matrix so that path can be exercised.

The specification is compiled and sealed with a SHA-256 digest before the cohort is opened, and `assert_sealed` refuses any specification edited after sealing. The ligand and its receptors are removed from the outcome signature, so the test cannot score the prior it came from. Statistical choices follow the single-cell best practices book (https://www.sc-best-practices.org/); `docs/architecture.md` records which ones and why.

A fixture whose statistics were hand-written is marked `DECLARED` rather than `COMPUTED`, and the adjudicator says so in the evidence passage instead of treating the numbers as measured.

## Batch 25: the local half of the pipeline

Most of a Tier 2 run needs no model. Python does the lookups, downloads and indexes the full text, verifies every quote, adjudicates and renders, so the research workers only judge. The project is a uv project with a committed lockfile.

```bash
uv sync                      # core install plus the dev group; adds nothing heavy
uv run pytest                # tests, spread over every core
uv run python scripts/batch_25/local_pipeline.py all        # prefetch, index, verify, dashboard
uv run python scripts/batch_25/local_pipeline.py prefetch --only 06,07 --jobs 2
uv run python scripts/batch_25/local_pipeline.py status
```

`local_pipeline.py` fans the prefetch and the full-text indexing out over a process pool sized to the machine (`os.process_cpu_count()`), with threads inside each process for the network waits. The verifier stays sequential on purpose, because the online-FDR test order is part of the result, and it refuses to adjudicate a programme twice into the same ledger. Rebuilding the ledger needs `--reverify --fresh-ledger`, which keeps the old ledger as a dated backup.

`prefetch.py` writes `prefetch.json` and a short `prefetch_digest.md` per programme. `passages.py` turns the full text of every candidate paper into a SQLite FTS5 sentence index (`fulltext.sqlite`, ignored by git), searchable with `passages.py search`. Every hit is an exact sentence with its paragraph, so a quote taken from it passes the verbatim verifier for the right reason. Full text comes from NCBI efetch in batches, with Europe PMC as the fallback.

The research workers follow `scripts/batch_25/WORKER_CONTRACT.md`. They report progress with `heartbeat.py`, and the dashboard (`render_dashboard.py`) shows one chip per subagent and one per local stage.

On another machine: install uv, clone the repository, run `uv sync`, and allow outbound HTTPS to the hosts the pipeline calls (omnipathdb.org, www.ebi.ac.uk, eutils.ncbi.nlm.nih.gov, clinicaltrials.gov, api.platform.opentargets.org, signor.uniroma2.it, api.crossref.org). PNG figures use cairosvg, which needs the Cairo library (`brew install cairo` on a Mac). Optional extras: `--extra spatial-lite` for the cohort simulator and Xenium executor, `--extra sourcing` for rebuilding the 25 fixtures, `--extra agents` for the original in-process LLM stack, which nothing imports today.
