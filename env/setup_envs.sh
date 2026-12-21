#!/usr/bin/env bash
# =============================================================================
# Reproducible Environment Provisioning Script
# Usage:
#   ./env/setup_envs.sh [agent|spatial|literature|all] [--backend uv|conda|mamba]
#
# Creates isolated, reproducible Python 3.12 environments from the declarative
# manifests in env/. With the default uv backend, environments are created
# inside env/.venvs/<name> so everything is self-contained and loadable via:
#   source env/load_env.sh [agent|spatial|literature]
# =============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
VENV_ROOT="${SCRIPT_DIR}/.venvs"
PYTHON_VERSION="3.12"

TARGET="${1:-agent}"
BACKEND="uv"

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backend)
      BACKEND="${2:?Missing backend value (uv|conda|mamba)}"
      shift 2
      ;;
    *)
      echo "Unknown option: $1" >&2
      echo "Usage: $0 [agent|spatial|literature|all] [--backend uv|conda|mamba]" >&2
      exit 1
      ;;
  esac
done

create_uv_env() {
  local env_name="$1"
  shift
  local req_files=("$@")
  local venv_dir="${VENV_ROOT}/${env_name}"

  if ! command -v uv >/dev/null 2>&1; then
    echo "Error: 'uv' is not installed or not on PATH." >&2
    exit 1
  fi

  echo "[setup_envs] Provisioning uv environment '${env_name}' (Python ${PYTHON_VERSION}) at ${venv_dir}"
  mkdir -p "${VENV_ROOT}"
  uv venv --python "${PYTHON_VERSION}" --clear "${venv_dir}"

  for req in "${req_files[@]}"; do
    echo "[setup_envs] Installing ${req} into '${env_name}'"
    uv pip install --python "${venv_dir}/bin/python" -r "${req}"
  done

  echo "[setup_envs] Installing local package in editable mode into '${env_name}'"
  uv pip install --python "${venv_dir}/bin/python" --no-deps -e "${REPO_ROOT}"
  echo "[setup_envs] Done: '${env_name}'. Activate with: source env/load_env.sh ${env_name}"
}

create_conda_env() {
  local tool="$1"
  local yml_file="$2"

  if ! command -v "${tool}" >/dev/null 2>&1; then
    echo "Error: '${tool}' is not installed or not on PATH." >&2
    exit 1
  fi

  echo "[setup_envs] Provisioning ${tool} environment from ${yml_file}"
  (cd "${SCRIPT_DIR}" && "${tool}" env update -f "${yml_file}" --prune || "${tool}" env create -f "${yml_file}")
}

provision_one() {
  local name="$1"
  case "${BACKEND}" in
    uv)
      case "${name}" in
        agent)
          create_uv_env "agent" "${SCRIPT_DIR}/requirements-agent.txt"
          ;;
        spatial)
          create_uv_env "spatial" "${SCRIPT_DIR}/requirements-agent.txt" "${SCRIPT_DIR}/requirements-spatial.txt"
          ;;
        literature)
          create_uv_env "literature" "${SCRIPT_DIR}/requirements-agent.txt" "${SCRIPT_DIR}/requirements-literature.txt"
          ;;
        *)
          echo "Error: unknown environment '${name}'. Choose agent, spatial, literature, or all." >&2
          exit 1
          ;;
      esac
      ;;
    conda|mamba)
      case "${name}" in
        agent)
          create_conda_env "${BACKEND}" "${SCRIPT_DIR}/agent-core.yml"
          ;;
        spatial)
          create_conda_env "${BACKEND}" "${SCRIPT_DIR}/spatial-bio.yml"
          ;;
        literature)
          create_conda_env "${BACKEND}" "${SCRIPT_DIR}/literature-rag.yml"
          ;;
        *)
          echo "Error: unknown environment '${name}'. Choose agent, spatial, literature, or all." >&2
          exit 1
          ;;
      esac
      ;;
    *)
      echo "Error: unsupported backend '${BACKEND}'. Use uv, conda, or mamba." >&2
      exit 1
      ;;
  esac
}

if [[ "${TARGET}" == "all" ]]; then
  provision_one "agent"
  provision_one "spatial"
  provision_one "literature"
else
  provision_one "${TARGET}"
fi
