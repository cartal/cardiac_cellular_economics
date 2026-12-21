"""CLI entry point for the NicheCompass Mechanistic Target Discovery workflow."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from nichecompass_agent.orchestrator import run_workflow

app = typer.Typer(
    name="nichecompass-agent",
    help="Falsifiable multi-agentic workflow for NicheCompass spatial target discovery.",
)
console = Console()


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
