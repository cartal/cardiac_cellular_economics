"""CLI entry point for the NicheCompass Mechanistic Target Discovery workflow."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from nichecompass_agent.orchestrator import run_workflow
from nichecompass_agent.spatial.pipeline import run_spatial_tier
from nichecompass_agent.spatial.simulate import CohortConfig, simulate_cohort

app = typer.Typer(
    name="nichecompass-agent",
    help="Falsifiable multi-agentic workflow for NicheCompass spatial target discovery.",
)
console = Console()


@app.command("simulate-cohort")
def simulate_cohort_cmd(
    out: Annotated[
        Path, typer.Option("--out", "-o", help="Where to write the cohort .npz.")
    ] = Path("data/cohorts/toy_cohort.npz"),
    donors: Annotated[int, typer.Option("--donors", help="Number of donors.")] = 12,
    cells_per_donor: Annotated[
        int, typer.Option("--cells-per-donor", help="Cells simulated per donor.")
    ] = 1800,
    seed: Annotated[int, typer.Option("--seed", help="Random seed.")] = 20261221,
) -> None:
    """Build the reproducible toy spatial cohort the executor runs on."""
    cohort = simulate_cohort(
        CohortConfig(n_donors=donors, cells_per_donor=cells_per_donor, seed=seed)
    )
    path = cohort.to_npz(out)
    table = Table(title="Simulated Spatial Cohort")
    table.add_column("Field", style="bold cyan")
    table.add_column("Value")
    table.add_row("Dataset", cohort.dataset_id)
    table.add_row("Cells", str(cohort.n_cells))
    table.add_row("Donors", str(cohort.n_donors))
    table.add_row("Data SHA-256", cohort.checksum())
    table.add_row("Path", str(path))
    console.print(table)


@app.command("spatial-test")
def spatial_test_cmd(
    fixture: Annotated[
        Path, typer.Option("--fixture", "-f", help="NicheCompass programme fixture.")
    ] = Path("data/toy_nichecompass_fixture.json"),
    output_dir: Annotated[
        Path, typer.Option("--output-dir", "-o", help="Where results are written.")
    ] = Path("output"),
    programme_index: Annotated[
        int, typer.Option("--programme-index", help="Which programme in the fixture.")
    ] = 0,
    cohort: Annotated[
        Path | None, typer.Option("--cohort", help="Cohort .npz; simulated if absent.")
    ] = None,
    niche: Annotated[
        str | None, typer.Option("--niche", help="Override the niche label to test.")
    ] = None,
    reference: Annotated[
        str | None,
        typer.Option("--reference", help="Compositional reference cell type."),
    ] = None,
    no_progression: Annotated[
        bool,
        typer.Option(
            "--no-progression",
            help="Pre-register no progression test, for data with no progression axis.",
        ),
    ] = False,
    test_spillover: Annotated[
        bool,
        typer.Option(
            "--test-spillover",
            help="Test segmentation spillover. Only for raw, uncorrected data.",
        ),
    ] = False,
    permutations: Annotated[
        int, typer.Option("--permutations", help="Permutations for the null.")
    ] = 999,
    seed: Annotated[int, typer.Option("--seed", help="Random seed.")] = 0,
) -> None:
    """Compile a sealed spatial test, execute it, and write computed statistics."""
    fixture_out, spec, result = run_spatial_tier(
        fixture_path=fixture,
        output_dir=output_dir,
        programme_index=programme_index,
        cohort_path=cohort,
        niche_override=niche,
        reference_cell_type=reference,
        test_progression_association=not no_progression,
        test_segmentation_spillover=test_spillover,
        n_permutations=permutations,
        random_seed=seed,
    )
    primary = next((a for a in result.arms if a.arm == "primary"), result.arms[0])
    table = Table(title=f"Spatial Test: {result.programme_name}")
    table.add_column("Field", style="bold cyan")
    table.add_column("Value")
    table.add_row("Spec SHA-256", spec.canonical_sha256)
    table.add_row("Dataset", f"{result.dataset_id} ({result.n_cells} cells, {result.n_donors} donors)")
    table.add_row("Contact effect", f"{primary.effect:.3f} (p={primary.empirical_p:.4f})")
    table.add_row(
        "Spillover gate",
        ("passed" if result.spillover.survives_spillover_gate else "FAILED")
        if result.spillover.tested
        else "not tested (assumed corrected upstream)",
    )
    table.add_row(
        "Composition gate",
        "passed" if result.composition.intrinsic_signal_persists_after_conditioning else "FAILED",
    )
    table.add_row("Moran's I", f"{result.moran.moran_i:.4f} (p={result.moran.empirical_p:.4f})")
    table.add_row("Gates passed", ", ".join(result.gates_passed) or "none")
    table.add_row("Gates failed", ", ".join(result.gates_failed) or "none")
    table.add_row("Spatial verdict", result.overall_spatial_verdict)
    table.add_row("Fixture written", str(fixture_out))
    console.print(table)


@app.command()
def run(
    fixture: Annotated[
        Path,
        typer.Option(
            "--fixture",
            "-f",
            help="Path to the NicheCompass aggregate JSON fixture.",
        ),
    ] = Path("data/toy_nichecompass_fixture.json"),
    output_dir: Annotated[
        Path,
        typer.Option(
            "--output-dir",
            "-o",
            help="Directory where dossier and figure artefacts will be written.",
        ),
    ] = Path("output"),
    checkpoint_db: Annotated[
        Path,
        typer.Option(
            "--checkpoint-db",
            help="SQLite database path for LangGraph checkpoints.",
        ),
    ] = Path(".checkpoints/langgraph_checkpoints.sqlite"),
    offline: Annotated[
        bool,
        typer.Option(
            "--offline/--live",
            help="Run in deterministic offline dry-run mode (default) or query live APIs.",
        ),
    ] = True,
    thread_id: Annotated[
        str,
        typer.Option(
            "--thread-id",
            help="LangGraph thread identifier for checkpoint persistence.",
        ),
    ] = "nichecompass_run_001",
) -> None:
    """Execute the end-to-end NicheCompass mechanistic target discovery pipeline."""
    dossier, paths = run_workflow(
        fixture_path=fixture,
        output_dir=output_dir,
        checkpoint_db=checkpoint_db,
        offline_mode=offline,
        thread_id=thread_id,
    )

    table = Table(title="NicheCompass Adjudication Summary")
    table.add_column("Field", style="bold cyan")
    table.add_column("Value")
    table.add_row("Programme", dossier.quadruple.programme_name)
    table.add_row("Overall Verdict", dossier.overall_verdict.value)
    table.add_row("Pre-Registration SHA-256", dossier.pre_registration_sha256)
    table.add_row("Revisions", str(dossier.revision_count))
    table.add_row("Dossier JSON", paths["dossier_json"])
    table.add_row("Dossier Markdown", paths["dossier_md"])
    table.add_row("Interactive HTML Report", paths["report_html"])
    table.add_row("Mechanism SVG", paths["figure_svg"])
    table.add_row("Mechanism PNG (300 DPI)", paths["figure_png"])
    table.add_row("Online-FDR Ledger", paths["online_fdr_ledger"])
    table.add_row("RO-Crate 1.3 Provenance", paths["ro_crate_metadata"])
    console.print(table)


if __name__ == "__main__":
    app()
