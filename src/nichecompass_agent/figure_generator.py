"""BioRender-style publication-grade vector mechanism figure generator.

Translates an adjudicated HierarchicalDossier into a clean flat-vector SVG
illustration and renders a 300 DPI PNG via CairoSVG. Visually depicts:
  1. Niche context banner with disease ontology IDs, cellular composition bar,
     and adjudication verdict badge.
  2. Sender cell (left) with membrane, nucleus, and secreted ligand icons.
  3. Extracellular space (centre) with directed signalling arrow, evidence
     badges, and adversarial caveat box.
  4. Receiver cell (right) with transmembrane receptors, intracellular cascade
     into the nucleus, and visually distinct prior-masked vs de novo add-on
     downstream gene programme pills.
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import cairosvg
import svgwrite

from nichecompass_agent import theme
from nichecompass_agent.schemas import (
    HierarchicalDossier,
    MechanismFigureSpec,
    NicheCompassInput,
    SpatialProvenanceKind,
    Verdict,
)

# Rendering follows the palette in nichecompass_agent.theme: a narrow cold
# range for everything, one warm accent reserved for the mechanism's own axis,
# hairline strokes, square corners, no shadows and no gradients.
FONT_FAMILY = "Inter, Helvetica, Arial, DejaVu Sans, sans-serif"

VERDICT_COLOURS: dict[Verdict, tuple[str, str]] = {
    Verdict.PROMOTE: (theme.PROMOTE, theme.PROMOTE_WASH),
    Verdict.REVISE: (theme.REVISE, theme.REVISE_WASH),
    Verdict.REJECT: (theme.REJECT, theme.REJECT_WASH),
}

# The composition bar is a background fact, not the claim, so it stays entirely
# inside the cold range plus sand. The accent belongs to the signalling axis.
COMPOSITION_PALETTE: list[str] = [
    theme.STEEL,
    theme.GREY_BLUE,
    theme.SAND,
    theme.SLATE,
    theme.HAZE,
    theme.MIST,
]


def build_figure_spec(
    dossier: HierarchicalDossier,
    nc_input: NicheCompassInput,
) -> MechanismFigureSpec:
    """Construct a typed MechanismFigureSpec from the adjudicated dossier."""
    q = dossier.quadruple
    stats = nc_input.aggregate_statistics
    enr = stats.programme_niche_enrichment
    prog = stats.progression_association

    badges = ["SIGNOR 4.0", "Open Targets", "Rummagene/GEO", "HumanBase"]
    if dossier.orthogonal_evaluation.protein_asymmetric_boost:
        badges.append("HPA v25.1 / PaxDb")

    caveats = [
        f"[{ch.severity.value}] {ch.category.replace('_', ' ')}: {ch.description[:78]}..."
        if len(ch.description) > 78
        else f"[{ch.severity.value}] {ch.category.replace('_', ' ')}: {ch.description}"
        for ch in dossier.adversarial_challenges[:2]
    ]

    prov = stats.spatial_provenance
    if prov.kind is SpatialProvenanceKind.COMPUTED:
        retention = (
            f"{prov.spillover_decontaminated_retention:.2f}"
            if prov.spillover_decontaminated_retention is not None
            else "n/a"
        )
        spatial_lines = [
            (
                f"Spatial test computed on {prov.dataset_id} "
                f"({prov.n_cells:,} cells, {prov.n_donors} donors): "
                f"contact effect {prov.contact_effect:.3f} (p={prov.contact_empirical_p:.4f}); "
                f"decontaminated retention {retention}; "
                f"Moran's I {prov.moran_i:.4f} (p={prov.moran_empirical_p:.4f})"
            ),
            (
                f"Gates passed: {', '.join(g.replace('_', ' ') for g in prov.gates_passed) or 'none'}  |  "
                f"failed: {', '.join(g.replace('_', ' ') for g in prov.gates_failed) or 'none'}  |  "
                f"{prov.spatial_verdict}  |  spec {prov.spec_sha256[:10]}  |  data {prov.dataset_sha256[:10]}"
            ),
        ]
    else:
        spatial_lines = [
            "Spatial statistics were declared in the input file; no spatial test was executed, "
            "so the segmentation-spillover and composition gates rest on the submitter's own numbers.",
        ]

    return MechanismFigureSpec(
        title=f"Mechanistic Spatial Hypothesis: {q.programme_name}",
        niche_name=dossier.niche.niche_name,
        disease_label=dossier.niche.disease_label,
        disease_ids=f"{dossier.niche.disease_efo_id} | {dossier.niche.disease_mondo_id}",
        overall_verdict=dossier.overall_verdict,
        pre_registration_hash_short=dossier.pre_registration_sha256[:12],
        cellular_composition=[
            {
                "cell_type": ct.cell_type,
                "proportion": ct.proportion_in_niche,
            }
            for ct in nc_input.cellular_composition
        ],
        sender_cell_type=q.sender_cell_type,
        receiver_cell_type=q.receiver_cell_type,
        ligands=q.mediating_ligands,
        receptors=q.mediating_receptors,
        prior_downstream_genes=q.downstream_prior_targets,
        de_novo_downstream_genes=q.downstream_de_novo_targets,
        evidence_badges=badges,
        adversarial_caveats=caveats,
        cohort_summary_line=(
            f"SDC Cohort ({stats.cohort_summary.n_donors_band} donors): "
            f"Niche-DE={enr.receiver_intrinsic_niche_de_effect:.2f} (p={enr.receiver_intrinsic_empirical_p:.4f}), "
            f"Progression rho={prog.pseudobulk_spearman_rho:.2f} (LODO consistent={prog.lodo_sign_consistent})"
        ),
        spatial_summary_lines=spatial_lines,
    )


def _draw_pill(
    dwg: svgwrite.Drawing,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    fill: str,
    stroke: str,
    text_colour: str = "#1F2B34",
    font_size: float = 12.0,
    bold: bool = False,
) -> None:
    dwg.add(
        dwg.rect(
            insert=(x, y),
            size=(w, h),
            rx=2,
            ry=h / 2.0,
            fill=fill,
            stroke=stroke,
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            text,
            insert=(x + w / 2.0, y + h / 2.0 + font_size * 0.35),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size=f"{font_size}px",
            font_weight="bold" if bold else "normal",
            fill=text_colour,
        )
    )


def generate_mechanism_svg(spec: MechanismFigureSpec, svg_path: str | Path) -> Path:
    """Render the BioRender-style vector diagram to an SVG file."""
    out_svg = Path(svg_path)
    out_svg.parent.mkdir(parents=True, exist_ok=True)

    width, height = 1400, 876
    dwg = svgwrite.Drawing(
        str(out_svg),
        size=(f"{width}px", f"{height}px"),
        viewBox=f"0 0 {width} {height}",
    )

    # Arrowhead marker definition
    marker = dwg.marker(
        id="arrow_dark",
        insert=(8, 4),
        size=(10, 8),
        orient="auto",
    )
    marker.add(dwg.path(d="M0,0 L8,4 L0,8 Z", fill="#4C626D"))
    dwg.defs.add(marker)

    # Crisp white canvas
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill="#FAFAF8"))
    dwg.add(
        dwg.rect(
            insert=(12, 12),
            size=(width - 24, height - 24),
            rx=2,
            ry=2,
            fill="#FAFAF8",
            stroke="#CBD5D8",
            stroke_width=0.9,
        )
    )

    # -----------------------------------------------------------------------
    # 1. Top Niche Context Banner
    # -----------------------------------------------------------------------
    dwg.add(
        dwg.rect(
            insert=(28, 28),
            size=(width - 56, 136),
            rx=2,
            ry=2,
            fill="#F2F3F0",
            stroke="#CBD5D8",
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            spec.title,
            insert=(48, 60),
            font_family=FONT_FAMILY,
            font_size="22px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )
    dwg.add(
        dwg.text(
            f"Niche: {spec.niche_name}   |   Indication: {spec.disease_label} ({spec.disease_ids})   |   Spec SHA-256: {spec.pre_registration_hash_short}",
            insert=(48, 86),
            font_family=FONT_FAMILY,
            font_size="13px",
            fill="#4C626D",
        )
    )

    # Adjudication verdict badge (top right of banner)
    v_stroke, v_fill = VERDICT_COLOURS[spec.overall_verdict]
    dwg.add(
        dwg.rect(
            insert=(width - 220, 42),
            size=(172, 42),
            rx=2,
            ry=2,
            fill=v_fill,
            stroke=v_stroke,
            stroke_width=1.1,
        )
    )
    dwg.add(
        dwg.text(
            f"VERDICT: {spec.overall_verdict.value}",
            insert=(width - 134, 68),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="14px",
            font_weight="bold",
            fill=v_stroke,
        )
    )

    # Cellular composition stacked bar inside banner
    bar_x, bar_y, bar_w, bar_h = 48.0, 104.0, width - 96.0, 18.0
    cursor_x = bar_x
    for idx, comp in enumerate(spec.cellular_composition):
        seg_w = max(4.0, bar_w * float(comp["proportion"]))
        colour = COMPOSITION_PALETTE[idx % len(COMPOSITION_PALETTE)]
        dwg.add(
            dwg.rect(
                insert=(cursor_x, bar_y),
                size=(seg_w, bar_h),
                fill=colour,
                stroke="#FAFAF8",
                stroke_width=0.9,
            )
        )
        cursor_x += seg_w

    # Composition legend row
    leg_x = 48.0
    for idx, comp in enumerate(spec.cellular_composition):
        colour = COMPOSITION_PALETTE[idx % len(COMPOSITION_PALETTE)]
        dwg.add(dwg.rect(insert=(leg_x, 132), size=(11, 11), rx=0, ry=0, fill=colour))
        label = f"{comp['cell_type']} ({float(comp['proportion']):.0%})"
        dwg.add(
            dwg.text(
                label,
                insert=(leg_x + 16, 142),
                font_family=FONT_FAMILY,
                font_size="11.5px",
                fill="#33454F",
            )
        )
        leg_x += 255.0

    # -----------------------------------------------------------------------
    # 2. Left Panel: Sender Cell
    # -----------------------------------------------------------------------
    dwg.add(
        dwg.text(
            "SENDER CELL",
            insert=(215, 200),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="13px",
            font_weight="bold",
            fill="#33454F",
        )
    )
    # Outer cell membrane
    dwg.add(
        dwg.rect(
            insert=(48, 214),
            size=(335, 450),
            rx=2,
            ry=2,
            fill="#E4E8E7",
            stroke="#33454F",
            stroke_width=1.1,
        )
    )
    # Inner membrane halo
    dwg.add(
        dwg.rect(
            insert=(58, 224),
            size=(315, 430),
            rx=2,
            ry=2,
            fill="none",
            stroke="#A9B8BF",
            stroke_width=0.9,
            stroke_dasharray="5,4",
        )
    )
    # Nucleus
    dwg.add(
        dwg.ellipse(
            center=(195, 425),
            r=(92, 108),
            fill="#CBD5D8",
            stroke="#33454F",
            stroke_width=1.1,
        )
    )
    dwg.add(
        dwg.text(
            "Nucleus",
            insert=(195, 418),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="13px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )
    dwg.add(
        dwg.text(
            spec.sender_cell_type,
            insert=(215, 266),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="16px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )
    dwg.add(
        dwg.text(
            "Neighbourhood Ligand Source",
            insert=(215, 622),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="12px",
            fill="#4C626D",
        )
    )

    # Secreted ligands emerging from sender membrane
    lig_y_start = 375
    for idx, lig in enumerate(spec.ligands[:3]):
        ly = lig_y_start + idx * 46
        _draw_pill(
            dwg,
            x=342,
            y=ly,
            w=86,
            h=30,
            text=lig,
            fill="#33454F",
            stroke="#1F2B34",
            text_colour="#FAFAF8",
            font_size=13,
            bold=True,
        )

    # -----------------------------------------------------------------------
    # 3. Centre Panel: Extracellular Space, Arrow, Badges, Caveats
    # -----------------------------------------------------------------------
    dwg.add(
        dwg.text(
            "EXTRACELLULAR SIGNALLING",
            insert=(582, 200),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="13px",
            font_weight="bold",
            fill="#33454F",
        )
    )
    # Directed paracrine arrow
    dwg.add(
        dwg.line(
            start=(438, 390),
            end=(715, 390),
            stroke="#4C626D",
            stroke_width=1.1,
            marker_end="url(#arrow_dark)",
        )
    )
    lig_label = ", ".join(spec.ligands) if spec.ligands else "Ligand"
    rec_label = " / ".join(spec.receptors) if spec.receptors else "Receptor"
    dwg.add(
        dwg.text(
            f"{lig_label} -> {rec_label}",
            insert=(578, 372),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="14px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )
    dwg.add(
        dwg.text(
            "Paracrine Niche Coupling (30 um kernel)",
            insert=(578, 412),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="11.5px",
            fill="#4C626D",
        )
    )

    # Evidence badges box
    dwg.add(
        dwg.rect(
            insert=(422, 224),
            size=(316, 122),
            rx=2,
            ry=2,
            fill="#F2F3F0",
            stroke="#CBD5D8",
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            "Independent Corroboration Layers",
            insert=(580, 248),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="12.5px",
            font_weight="bold",
            fill="#33454F",
        )
    )
    for idx, badge in enumerate(spec.evidence_badges[:6]):
        col = idx % 2
        row = idx // 2
        _draw_pill(
            dwg,
            x=436 + col * 148,
            y=260 + row * 28,
            w=138,
            h=22,
            text=badge,
            fill="#E7EBEC",
            stroke="#33454F",
            text_colour="#1F2B34",
            font_size=10.5,
            bold=True,
        )

    # Adversarial caveats box
    dwg.add(
        dwg.rect(
            insert=(422, 468),
            size=(316, 176),
            rx=2,
            ry=2,
            fill=theme.SURFACE_SUNK,
            stroke=theme.HAIRLINE,
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            "Adversarial Stress-Test Caveats",
            insert=(580, 492),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="12.5px",
            font_weight="bold",
            fill=theme.INK_STRONG,
        )
    )
    if spec.adversarial_caveats:
        y_cav = 516
        for cav in spec.adversarial_caveats[:2]:
            wrapped = textwrap.wrap(cav, width=44)[:3]
            for line_idx, line_text in enumerate(wrapped):
                prefix = "- " if line_idx == 0 else "  "
                dwg.add(
                    dwg.text(
                        f"{prefix}{line_text}",
                        insert=(436, y_cav + line_idx * 15),
                        font_family=FONT_FAMILY,
                        font_size="10.8px",
                        fill=theme.INK_STRONG,
                    )
                )
            y_cav += 62
    else:
        dwg.add(
            dwg.text(
                "No unresolved adversarial caveats.",
                insert=(580, 540),
                text_anchor="middle",
                font_family=FONT_FAMILY,
                font_size="11.5px",
                fill=theme.INK_STRONG,
            )
        )

    # -----------------------------------------------------------------------
    # 4. Right Panel: Receiver Cell, Receptors, Cascade, Gene Programme
    # -----------------------------------------------------------------------
    dwg.add(
        dwg.text(
            "RECEIVER CELL & ACTIVATED GENE PROGRAMME",
            insert=(1065, 200),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="13px",
            font_weight="bold",
            fill=theme.INK_STRONG,
        )
    )
    # Outer receiver membrane
    dwg.add(
        dwg.rect(
            insert=(770, 214),
            size=(584, 450),
            rx=2,
            ry=2,
            fill=theme.SURFACE,
            stroke=theme.HAIRLINE,
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            spec.receiver_cell_type,
            insert=(1065, 256),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="16px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )

    # Transmembrane receptors embedded on left membrane edge
    rec_y_start = 335
    for idx, rec in enumerate(spec.receptors[:3]):
        ry = rec_y_start + idx * 46
        _draw_pill(
            dwg,
            x=728,
            y=ry,
            w=92,
            h=30,
            text=rec,
            fill="#C8792F",
            stroke="#8E5420",
            text_colour="#FAFAF8",
            font_size=12.5,
            bold=True,
        )

    # Intracellular signalling cascade arrow into receiver nucleus
    dwg.add(
        dwg.line(
            start=(832, 396),
            end=(904, 396),
            stroke="#8E5420",
            stroke_width=2.6,
            stroke_dasharray="6,3",
            marker_end="url(#arrow_dark)",
        )
    )

    # Receiver nucleus enclosing the activated transcriptional programme
    dwg.add(
        dwg.rect(
            insert=(916, 276),
            size=(410, 356),
            rx=2,
            ry=2,
            fill=theme.SURFACE,
            stroke=theme.HAIRLINE,
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            "Receiver Nucleus: Activated Gene Programme",
            insert=(1121, 306),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="13.5px",
            font_weight="bold",
            fill=theme.INK_STRONG,
        )
    )

    # Prior-masked downstream genes
    dwg.add(
        dwg.text(
            "Prior-Masked Targets (OmniPath / NicheNet)",
            insert=(940, 336),
            font_family=FONT_FAMILY,
            font_size="11.5px",
            font_weight="bold",
            fill="#4C626D",
        )
    )
    for idx, gene in enumerate(spec.prior_downstream_genes[:8]):
        col = idx % 4
        row = idx // 4
        _draw_pill(
            dwg,
            x=940 + col * 92,
            y=348 + row * 34,
            w=84,
            h=26,
            text=gene,
            fill="#E4E8E7",
            stroke="#4C626D",
            text_colour="#33454F",
            font_size=11.5,
            bold=False,
        )

    # De novo add-on downstream genes (visually highlighted)
    dwg.add(
        dwg.text(
            "De Novo Add-On Targets (Unmasked, Independent)",
            insert=(940, 456),
            font_family=FONT_FAMILY,
            font_size="11.5px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )
    for idx, gene in enumerate(spec.de_novo_downstream_genes[:8]):
        col = idx % 4
        row = idx // 4
        _draw_pill(
            dwg,
            x=940 + col * 92,
            y=468 + row * 36,
            w=84,
            h=28,
            text=gene,
            fill="#E7EBEC",
            stroke="#33454F",
            text_colour="#1F2B34",
            font_size=12,
            bold=True,
        )

    dwg.add(
        dwg.text(
            "Prior overlap tagged PRIOR_RECOVERY; de novo targets carry independent weight.",
            insert=(1121, 608),
            text_anchor="middle",
            font_family=FONT_FAMILY,
            font_size="10.5px",
            fill=theme.INK_MUTED,
        )
    )

    # -----------------------------------------------------------------------
    # 5. Footer Legend & Cohort Summary
    # -----------------------------------------------------------------------
    dwg.add(
        dwg.rect(
            insert=(28, 692),
            size=(width - 56, 156),
            rx=2,
            ry=2,
            fill="#F2F3F0",
            stroke="#CBD5D8",
            stroke_width=0.9,
        )
    )
    dwg.add(
        dwg.text(
            spec.cohort_summary_line,
            insert=(48, 724),
            font_family=FONT_FAMILY,
            font_size="12.5px",
            font_weight="bold",
            fill="#1F2B34",
        )
    )

    for idx, line in enumerate(spec.spatial_summary_lines[:2]):
        dwg.add(
            dwg.text(
                line,
                insert=(48, 746 + idx * 20),
                font_family=FONT_FAMILY,
                font_size="11px",
                fill=theme.INK_MUTED,
            )
        )

    # Legend items
    _draw_pill(dwg, 48, 800, 110, 24, "Secreted Ligand", "#33454F", "#1F2B34", "#FAFAF8", 10.5, True)
    _draw_pill(dwg, 174, 800, 130, 24, "Receiver Receptor", "#C8792F", "#8E5420", "#FAFAF8", 10.5, True)
    _draw_pill(dwg, 320, 800, 145, 24, "Prior-Masked Target", "#E4E8E7", "#4C626D", "#33454F", 10.5, False)
    _draw_pill(dwg, 481, 800, 165, 24, "De Novo Add-On Target", "#E7EBEC", "#33454F", "#1F2B34", 10.5, True)
    dwg.add(
        dwg.text(
            "Commercial licence guardrails active (OmniPath license=commercial; HPA NC subsets excluded).",
            insert=(670, 816),
            font_family=FONT_FAMILY,
            font_size="11.5px",
            fill="#4C626D",
        )
    )

    dwg.save(pretty=True)
    return out_svg


def render_mechanism_figure(
    dossier: HierarchicalDossier,
    nc_input: NicheCompassInput,
    svg_path: str | Path,
    png_path: str | Path,
    dpi: int = 300,
) -> tuple[Path, Path]:
    """Generate both the SVG and high-resolution (300 DPI) PNG mechanism figure."""
    spec = build_figure_spec(dossier, nc_input)
    out_svg = generate_mechanism_svg(spec, svg_path)
    out_png = Path(png_path)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    scale = dpi / 96.0
    cairosvg.svg2png(url=str(out_svg), write_to=str(out_png), scale=scale)
    return out_svg, out_png
