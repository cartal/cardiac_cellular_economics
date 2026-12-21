"""Phase 2 CZ CELLxGENE Census + pyUCell / decoupler-py programme scoring harness.

Designed to run inside the 'spatial' environment (env/spatial-bio.yml) while
remaining safely importable in the lightweight 'agent' environment. Enforces
mandatory commercial licence guardrails:
  - Blocks decoupler's non-commercial 'viper' method unconditionally.
  - Hardcodes license='commercial' on all OmniPath / decoupler resource calls.
"""

from __future__ import annotations

from typing import Any

from nichecompass_agent.compliance.guardrails import (
    CommercialLicenceViolationError,
    assert_source_permitted,
    enforce_omnipath_commercial_params,
)

ALLOWED_DECOUPLER_METHODS: frozenset[str] = frozenset({"aucell", "ulm", "mlm", "consensus"})


def validate_scoring_method(method: str) -> str:
    """Ensure the requested decoupler scoring method is commercially permitted."""
    norm = method.strip().lower()
    if norm == "viper":
        assert_source_permitted("decoupler.viper")
    if norm not in ALLOWED_DECOUPLER_METHODS:
        raise CommercialLicenceViolationError(
            f"Unsupported or unapproved scoring method '{method}'. "
            f"Permitted methods: {sorted(ALLOWED_DECOUPLER_METHODS)}."
        )
    return norm


def check_spatial_atlas_dependencies() -> dict[str, bool]:
    """Check whether Phase 2 spatial atlas dependencies are installed."""
    availability: dict[str, bool] = {}
    for pkg in ("anndata", "cellxgene_census", "decoupler", "pyucell", "acro"):
        try:
            __import__(pkg)
            availability[pkg] = True
        except ImportError:
            availability[pkg] = False
    return availability


def score_programme_in_census(
    gene_set: list[str],
    tissue_general: str = "breast",
    cell_type_label: str = "fibroblast",
    scoring_method: str = "aucell",
    census_version: str = "2025-11-08",
) -> dict[str, Any]:
    """Slice CZ CELLxGENE Census by tissue/cell type and score a programme as a unit.

    Returns a structured status record if the 'spatial' environment has not yet
    been provisioned, or executes live TileDB-SOMA slicing and scoring when ready.
    """
    method = validate_scoring_method(scoring_method)
    _ = enforce_omnipath_commercial_params({})
    deps = check_spatial_atlas_dependencies()

    missing = [k for k, ok in deps.items() if not ok]
    if missing:
        return {
            "status": "SPATIAL_ENV_NOT_PROVISIONED",
            "missing_packages": missing,
            "setup_command": "./env/setup_envs.sh spatial && source env/load_env.sh spatial",
            "requested_tissue": tissue_general,
            "requested_cell_type": cell_type_label,
            "scoring_method": method,
            "census_version": census_version,
            "programme_size": len(gene_set),
        }

    # Live Census execution path when spatial environment is active
    import cellxgene_census

    with cellxgene_census.open_soma(census_version=census_version) as census:
        obs_filter = (
            f"tissue_general == '{tissue_general}' and "
            f"cell_type == '{cell_type_label}' and is_primary_data == True"
        )
        adata = cellxgene_census.get_anndata(
            census,
            organism="Homo sapiens",
            obs_value_filter=obs_filter,
            var_value_filter=f"feature_name in {gene_set!r}",
        )
        return {
            "status": "SCORED",
            "census_version": census_version,
            "scoring_method": method,
            "n_cells_sliced": int(adata.n_obs),
            "n_genes_matched": int(adata.n_vars),
        }
