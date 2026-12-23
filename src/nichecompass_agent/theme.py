"""One palette for every rendered artefact.

The brief was a minimalistic look in the colours of *Dunkirk* (2017). Hoyte van
Hoytema shot it on 65 mm with a cold, heavily desaturated grade: wet sand, grey
sea, overcast sky, steel hulls, and only two warm notes in the whole film, the
amber of fire and the muted oxide of rust and blood. That translates into a
figure palette with a narrow cold range doing nearly all the work and a single
warm accent reserved for the thing that matters.

The rules that follow from it, and that the renderers keep to:

- one accent, used only for the mechanism's own axis;
- no gradients, no shadows, no rounded decoration;
- hairline strokes, flat fills, and whitespace instead of boxes;
- status colours that stay inside the grade rather than arriving as traffic
  lights.

Every colour in this module is flat and desaturated on purpose. If a chart needs
a sixth category, the answer is usually fewer categories.
"""

from __future__ import annotations

# --- the cold range, dark to pale -----------------------------------------
NIGHT = "#141B21"  # near-black, the mole's hull
DEEP = "#1F2B34"  # darkest usable text
STEEL = "#33454F"  # primary ink
SLATE = "#4C626D"  # secondary ink
GREY_BLUE = "#78909C"  # tertiary ink, hairlines
HAZE = "#A9B8BF"  # disabled, grid
MIST = "#CBD5D8"  # borders
FOG = "#E4E8E7"  # panel fill
BONE = "#F2F3F0"  # page fill
WHITE = "#FAFAF8"  # paper

# --- the two warm notes ----------------------------------------------------
SAND = "#C8B18B"  # wet sand, the one neutral warm
AMBER = "#C8792F"  # fire. The accent. Used sparingly.
AMBER_DEEP = "#8E5420"
AMBER_WASH = "#F3EADF"

OXIDE = "#9C5244"  # rust and blood: refusal
OXIDE_DEEP = "#6E382E"
OXIDE_WASH = "#F0E6E3"

# --- status, kept inside the grade ----------------------------------------
# Promote is not green; it is the cold steel of something that held. Revise is
# the sand. Reject is the oxide. Nothing in this palette shouts.
PROMOTE = STEEL
PROMOTE_WASH = "#E7EBEC"
PROMOTE_DEEP = DEEP

REVISE = "#9A8459"
REVISE_WASH = "#EFEBE1"
REVISE_DEEP = "#6B5A38"

REJECT = OXIDE
REJECT_WASH = OXIDE_WASH
REJECT_DEEP = OXIDE_DEEP

# --- categorical series, cold first ---------------------------------------
SERIES: tuple[str, ...] = (
    STEEL,
    GREY_BLUE,
    SAND,
    SLATE,
    AMBER,
    HAZE,
)

# --- semantic roles --------------------------------------------------------
INK = STEEL
INK_STRONG = DEEP
INK_MUTED = SLATE
INK_FAINT = GREY_BLUE
HAIRLINE = MIST
GRID = FOG
SURFACE = WHITE
SURFACE_SUNK = BONE
ACCENT = AMBER
ACCENT_DEEP = AMBER_DEEP
ACCENT_WASH = AMBER_WASH

# Provenance of a gene: a prior-masked gene is background, a de novo gene is the
# one the programme contributed, so the de novo genes carry the accent.
PRIOR_MASKED = GREY_BLUE
PRIOR_MASKED_WASH = FOG
DE_NOVO = AMBER
DE_NOVO_WASH = AMBER_WASH

# Spatial evidence that was computed rather than declared gets the accent too,
# because that distinction is the one a reader must not miss.
COMPUTED = AMBER
DECLARED = HAZE

# --- type ------------------------------------------------------------------
FONT_STACK = (
    "'Inter', 'Helvetica Neue', 'Segoe UI', system-ui, -apple-system, sans-serif"
)
FONT_MONO = "'JetBrains Mono', 'SF Mono', 'Menlo', monospace"
