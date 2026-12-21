# NicheCompass Mechanistic Target Discovery Agent

A modular, falsifiable Python multi-agentic workflow that transforms NicheCompass spatial gene programmes into mechanistically grounded target hypothesis dossiers and publication-grade, BioRender-style vector mechanism figures.

## Repository Structure

```text
.
├── configs/
│   └── licence_policy.yaml          # Commercial licence allowlist and blocklist
├── data/
│   ├── raw/                         # Local spatial inputs (ignored by git)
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
│       ├── figure_generator.py      # BioRender-style SVG and 300 DPI PNG visualiser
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
