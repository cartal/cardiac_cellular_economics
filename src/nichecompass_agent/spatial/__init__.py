"""The deterministic spatial statistics tier.

The language model reasons; this package measures. Nothing in here calls a
model, and nothing outside it computes a p-value.
"""

from nichecompass_agent.spatial.bridge import aggregate_statistics_from_result
from nichecompass_agent.spatial.compiler import compile_spatial_spec
from nichecompass_agent.spatial.executor import run_spatial_test
from nichecompass_agent.spatial.simulate import (
    Cohort,
    CohortConfig,
    ToyCohort,
    simulate_cohort,
)
from nichecompass_agent.spatial.spec import (
    SpatialTestResult,
    SpatialTestSpec,
    SpecDriftError,
    assert_sealed,
)

__all__ = [
    "CohortConfig",
    "SpatialTestResult",
    "SpatialTestSpec",
    "SpecDriftError",
    "Cohort",
    "ToyCohort",
    "aggregate_statistics_from_result",
    "assert_sealed",
    "compile_spatial_spec",
    "run_spatial_test",
    "simulate_cohort",
]
