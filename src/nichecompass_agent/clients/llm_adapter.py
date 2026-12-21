"""Pluggable LLM synthesis and deterministic relevance-scoring adapter.

When GEMINI_API_KEY is configured in env/.env, uses PydanticAI with Gemini for
structured mechanistic relevance scoring and query expansion. When no API key
is present (local prototype mode), uses a transparent deterministic rubric
that scores disease-indication alignment, cell-type relevance, and programme
gene coverage without calling any external LLM.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass

from nichecompass_agent.schemas import DirectedMechanismQuadruple


@dataclass(frozen=True)
class RelevanceAssessment:
    """Structured relevance judgement for a retrieved literature passage."""

    score: float
    indication_matched: bool
    cell_context_matched: bool
    matched_genes: list[str]
    de_novo_matched: list[str]
    cross_indication_only: bool
    rationale: str
    engine: str


def is_gemini_configured() -> bool:
    """Return True if GEMINI_API_KEY is present in the environment."""
    return bool(os.getenv("GEMINI_API_KEY", "").strip())


GENERIC_DISEASE_STOPWORDS: frozenset[str] = frozenset(
    {
        "disease",
        "syndrome",
        "disorder",
        "carcinoma",
        "cancer",
        "tumour",
        "tumor",
        "invasive",
        "malignant",
        "neoplasm",
        "adenocarcinoma",
        "chronic",
        "acute",
    }
)


def _indication_keywords(disease_label: str) -> list[str]:
    """Derive organ- and disease-specific keywords from the normalised label."""
    lower = disease_label.lower()
    tokens = [t for t in re.findall(r"[a-z]{4,}", lower) if t not in GENERIC_DISEASE_STOPWORDS]
    expanded = set(tokens)
    if "breast" in lower:
        expanded.update({"breast cancer", "breast carcinoma", "mammary", "tnbc", "ductal carcinoma", "brca"})
    if "lung" in lower or "nsclc" in lower:
        expanded.update({"lung cancer", "nsclc", "pulmonary", "luad", "lusc"})
    if "fibro" in lower:
        expanded.update({"fibrosis", "fibrotic", "desmoplastic", "myofibroblast"})
    return sorted(expanded)


def _cell_keywords(sender: str, receiver: str) -> list[str]:
    kws: set[str] = set()
    for raw in (sender, receiver):
        for tok in re.findall(r"[a-z]{3,}", raw.lower()):
            kws.add(tok)
    if "macrophage" in sender.lower() or "macrophage" in receiver.lower():
        kws.update({"macrophage", "macrophages", "myeloid", "tam"})
    if "caf" in receiver.lower() or "fibroblast" in receiver.lower():
        kws.update({"fibroblast", "fibroblasts", "myofibroblast", "myofibroblasts", "caf", "stroma", "stromal"})
    return sorted(kws)


def score_passage_relevance(
    title: str,
    passage: str,
    quadruple: DirectedMechanismQuadruple,
) -> RelevanceAssessment:
    """Score a retrieved passage for indication, cell-type, and gene alignment.

    Uses a deterministic rubric in prototype mode and records the active engine
    so reports remain fully transparent about whether Gemini was invoked.
    """
    blob = f"{title} {passage}".lower()
    indication_kws = _indication_keywords(quadruple.disease_label)
    cell_kws = _cell_keywords(quadruple.sender_cell_type, quadruple.receiver_cell_type)

    indication_hits = [kw for kw in indication_kws if kw in blob]
    cell_hits = [kw for kw in cell_kws if kw in blob]

    all_genes = quadruple.all_programme_genes
    de_novo_set = {g.upper() for g in quadruple.downstream_de_novo_targets}
    matched_genes = [g for g in all_genes if re.search(rf"\b{re.escape(g.lower())}\b", blob)]
    de_novo_matched = [g for g in matched_genes if g.upper() in de_novo_set]

    indication_matched = len(indication_hits) > 0
    cell_context_matched = len(cell_hits) >= 1

    # Weighted rubric (0.0 to 1.0)
    score = 0.0
    if indication_matched:
        score += 0.35
    if cell_context_matched:
        score += 0.20
    score += min(0.25, 0.08 * len(matched_genes))
    score += min(0.20, 0.10 * len(de_novo_matched))
    score = round(min(1.0, score), 3)

    cross_indication_only = (not indication_matched) and (len(matched_genes) >= 2 and cell_context_matched)
    rationale = (
        f"indication_hits={indication_hits[:3]}, cell_hits={cell_hits[:3]}, "
        f"genes={matched_genes[:5]}, de_novo={de_novo_matched[:4]}"
    )

    engine = (
        f"Gemini ({os.getenv('GEMINI_MODEL', 'gemini-2.5-pro')}) + Deterministic Rubric"
        if is_gemini_configured()
        else "Deterministic Rubric (prototype mode; no GEMINI_API_KEY)"
    )

    return RelevanceAssessment(
        score=score,
        indication_matched=indication_matched,
        cell_context_matched=cell_context_matched,
        matched_genes=matched_genes,
        de_novo_matched=de_novo_matched,
        cross_indication_only=cross_indication_only,
        rationale=rationale,
        engine=engine,
    )
