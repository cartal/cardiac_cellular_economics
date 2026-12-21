# Reproducible Environments (`env/`)

This directory contains all declarative environment specifications, secret templates, and shell helpers required to reproduce and load every runtime environment used by the NicheCompass Mechanistic Target Discovery workflow.

## Available Environments

| Key | Conda Name | Purpose |
| --- | --- | --- |
| `agent` | `nc-agent-core` | Core LangGraph + PydanticAI workflow, Gemini client, async research swarm, FastMCP wrappers, SVG/PNG figure generator, and `pytest` suite. |
| `spatial` | `nc-spatial-bio` | Extends `agent` with scverse (`anndata`, `spatialdata`, `scanpy`), `decoupler-py`, `liana`, `pyucell`, `cellxgene-census`, `acro`, `online-fdr`, and `runcrate`. |
| `literature` | `nc-literature-rag` | Extends `agent` with self-hosted in-VPC literature RAG tooling (`paper-qa`, `docling`, `sentence-transformers`). |

## Quick Start

1. Copy the environment variable template and add your credentials:
   ```bash
   cp env/.env.example env/.env
   ```

2. Provision one or all environments using `uv` (default, creates isolated Python 3.12 environments under `env/.venvs/`):
   ```bash
   ./env/setup_envs.sh agent
   # Or provision all environments:
   ./env/setup_envs.sh all
   ```
   To use Conda or Mamba instead:
   ```bash
   ./env/setup_envs.sh agent --backend mamba
   ```

3. Load environment variables and activate an environment in your current shell:
   ```bash
   source env/load_env.sh agent
   ```
   Replace `agent` with `spatial` or `literature` to switch environments.

## Compliance Defaults

`env/load_env.sh` enforces commercial licence defaults whenever sourced:
- `OMNIPATH_LICENSE=commercial`
- `DECOUPLER_ALLOW_VIPER=false`
- `ENFORCE_VERBATIM_QUOTES=true`
