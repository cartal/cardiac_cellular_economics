"""Run the spatial tier for one programme and hand the pipeline real numbers.

The order matters and is enforced here: compile a specification from the
programme's schema, seal it, and only then touch the cohort. The sealed digest
travels with the result into the fixture, so a dossier can be traced back to the
exact test that produced its spatial evidence.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from nichecompass_agent.schemas import NicheCompassInput
from nichecompass_agent.spatial.bridge import aggregate_statistics_from_result
from nichecompass_agent.spatial.compiler import compile_spatial_spec
from nichecompass_agent.spatial.executor import run_spatial_test
from nichecompass_agent.spatial.simulate import CohortConfig, Cohort, simulate_cohort
from nichecompass_agent.spatial.spec import SpatialTestResult, SpatialTestSpec


def load_or_simulate_cohort(
    cohort_path: str | Path | None = None, config: CohortConfig | None = None
) -> Cohort:
    """Load a cohort from disk, or build the reproducible toy cohort."""
    if cohort_path is not None and Path(cohort_path).exists():
        return Cohort.from_npz(cohort_path)
    return simulate_cohort(config)


def run_spatial_tier(
    fixture_path: str | Path,
    output_dir: str | Path = "output",
    programme_index: int = 0,
    cohort_path: str | Path | None = None,
    cohort_config: CohortConfig | None = None,
    niche_override: str | None = None,
    reference_cell_type: str | None = None,
    test_progression_association: bool = True,
    test_segmentation_spillover: bool = False,
    n_permutations: int = 999,
    random_seed: int = 0,
) -> tuple[Path, SpatialTestSpec, SpatialTestResult]:
    """Compile, seal, execute, and write a fixture carrying computed statistics.

    Returns the path of the new fixture, the sealed specification and the result.
    """
    raw: dict[str, Any] = json.loads(Path(fixture_path).read_text(encoding="utf-8"))
    nc_input = NicheCompassInput.model_validate(raw)
    programme = nc_input.gene_programmes[programme_index]

    # 1. Compile and seal. The cohort has not been opened at this point.
    spec = compile_spatial_spec(
        nc_input,
        programme,
        n_permutations=n_permutations,
        random_seed=random_seed,
        reference_cell_type=reference_cell_type,
    )
    # Overrides are applied by re-sealing a copy, never by mutating a sealed
    # object, so the digest always matches what was executed. They are all
    # choices about the test, made before the cohort is opened.
    update: dict[str, Any] = {}
    if niche_override:
        update["niche"] = niche_override
    if not test_progression_association:
        update["test_progression_association"] = False
    if test_segmentation_spillover:
        update["test_segmentation_spillover"] = True
    if update:
        spec = spec.model_copy(update={**update, "canonical_sha256": ""}).seal()

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    spec_path = out / "spatial_test_spec.json"
    spec_path.write_text(spec.model_dump_json(indent=2), encoding="utf-8")

    # 2. Only now is the cohort opened.
    cohort = load_or_simulate_cohort(cohort_path, cohort_config)
    result = run_spatial_test(cohort, spec)
    (out / "spatial_test_result.json").write_text(
        result.model_dump_json(indent=2), encoding="utf-8"
    )

    # 3. Replace the declared statistics with the computed ones.
    raw["aggregate_statistics"] = aggregate_statistics_from_result(result, spec).model_dump(
        mode="json"
    )
    raw["fixture_metadata"]["upstream_artefacts_status"] = (
        "SPILLOVER_AND_COMPOSITION_TESTED_IN_PIPELINE"
        if spec.test_segmentation_spillover
        else "SPILLOVER_ASSUMED_CORRECTED_UPSTREAM__COMPOSITION_TESTED_IN_PIPELINE"
    )
    fixture_out = out / "fixture_with_computed_statistics.json"
    fixture_out.write_text(json.dumps(raw, indent=2), encoding="utf-8")
    return fixture_out, spec, result
