#!/usr/bin/env bash
# =============================================================================
# Reproducible Environment Loader
# Usage (must be sourced so exports and activation persist in your shell):
#   source env/load_env.sh [agent|spatial|literature]
#
# 1. Loads environment variables from env/.env (or root .env if present).
# 2. Enforces mandatory commercial licence defaults.
# 3. Activates the selected Python environment from env/.venvs/<name>
#    (or falls back to the corresponding conda/mamba environment).
# =============================================================================

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
  echo "Error: this script must be sourced, not executed directly." >&2
  echo "Run: source env/load_env.sh [agent|spatial|literature]" >&2
  exit 1
fi

_NC_ENV_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
_NC_REPO_ROOT="$(cd "${_NC_ENV_DIR}/.." && pwd)"
_NC_TARGET="${1:-agent}"

# 1. Load .env variables if available
_NC_DOTENV=""
if [[ -f "${_NC_ENV_DIR}/.env" ]]; then
  _NC_DOTENV="${_NC_ENV_DIR}/.env"
elif [[ -f "${_NC_REPO_ROOT}/.env" ]]; then
  _NC_DOTENV="${_NC_REPO_ROOT}/.env"
fi

if [[ -n "${_NC_DOTENV}" ]]; then
  set -a
  # shellcheck disable=SC1090
  source "${_NC_DOTENV}"
  set +a
  echo "[load_env] Loaded environment variables from ${_NC_DOTENV}"
else
  echo "[load_env] Notice: no .env file found. Copy env/.env.example to env/.env to configure API keys."
fi

# 2. Enforce mandatory commercial compliance defaults
export OMNIPATH_LICENSE="${OMNIPATH_LICENSE:-commercial}"
export DECOUPLER_ALLOW_VIPER="${DECOUPLER_ALLOW_VIPER:-false}"
export ENFORCE_VERBATIM_QUOTES="${ENFORCE_VERBATIM_QUOTES:-true}"

# 3. Activate Python environment
_NC_VENV_ACTIVATE="${_NC_ENV_DIR}/.venvs/${_NC_TARGET}/bin/activate"
case "${_NC_TARGET}" in
  agent)      _NC_CONDA_NAME="nc-agent-core" ;;
  spatial)    _NC_CONDA_NAME="nc-spatial-bio" ;;
  literature) _NC_CONDA_NAME="nc-literature-rag" ;;
  *)
    echo "[load_env] Error: unknown environment '${_NC_TARGET}'. Choose agent, spatial, or literature." >&2
    return 1
    ;;
esac

if [[ -f "${_NC_VENV_ACTIVATE}" ]]; then
  # shellcheck disable=SC1090
  source "${_NC_VENV_ACTIVATE}"
  echo "[load_env] Activated uv environment '${_NC_TARGET}' ($(python --version 2>&1))"
elif command -v conda >/dev/null 2>&1; then
  conda activate "${_NC_CONDA_NAME}"
  echo "[load_env] Activated conda environment '${_NC_CONDA_NAME}'"
elif command -v mamba >/dev/null 2>&1; then
  mamba activate "${_NC_CONDA_NAME}"
  echo "[load_env] Activated mamba environment '${_NC_CONDA_NAME}'"
else
  echo "[load_env] Environment '${_NC_TARGET}' is not provisioned yet." >&2
  echo "[load_env] Run: ./env/setup_envs.sh ${_NC_TARGET}" >&2
  return 1
fi

unset _NC_ENV_DIR _NC_REPO_ROOT _NC_TARGET _NC_DOTENV _NC_VENV_ACTIVATE _NC_CONDA_NAME
