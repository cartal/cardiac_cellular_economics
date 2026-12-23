"""The audit trail must name the model that really wrote each file, from the measured cost record."""

from __future__ import annotations

import json
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts" / "batch_25"
sys.path.insert(0, str(SCRIPTS))

import assemble_and_run  # noqa: E402


def _costs(batch: Path, workers: list[dict]) -> None:
    (batch / "worker_cost.json").write_text(json.dumps({"workers": workers}), encoding="utf-8")


def _worker(programme: str, role: str, model: str, tokens: int, **extra: object) -> dict:
    phase = "B" if role == "B" else "A"
    return {"programme": programme, "phase": phase, "role": role, "model": model,
            "tokens": tokens, "tool_uses": 20, "duration_s": 150, **extra}


def test_model_comes_from_the_measured_record_not_from_the_role(tmp_path: Path) -> None:
    programme = tmp_path / "99_demo_gp"
    programme.mkdir()
    _costs(tmp_path, [
        _worker("99_demo_gp", "A1", "sonnet-5.5 high", 140_000),
        _worker("98_other_gp", "A2", "opus", 1),
    ])
    trace = assemble_and_run.normalise_trace(
        {"agent_role": "literature_researcher", "notes": "kept"}, programme, "phase_a_literature.json", 3
    )
    assert trace["model_id"] == "claude-sonnet-5-5"
    assert trace["phase"] == "A1"
    assert "kept" in trace["notes"]
    assert "reasoning effort high" in trace["notes"]
    assert "140,000 tokens" in trace["notes"]


def test_a_role_with_several_attempts_names_the_last_one(tmp_path: Path) -> None:
    programme = tmp_path / "99_demo_gp"
    programme.mkdir()
    _costs(tmp_path, [
        _worker("99_demo_gp", "B", "opus", 130_000, note="cut off by the usage limit"),
        _worker("99_demo_gp", "B", "opus", 120_000, note="finished the predecessor partial file"),
    ])
    trace = assemble_and_run.normalise_trace(
        {"agent_role": "adversarial_cross_examiner"}, programme, "phase_b_adversarial.json", 4
    )
    assert trace["model_id"] == "claude-opus-5"
    assert "120,000 tokens" in trace["notes"]
    assert "2 attempts" in trace["notes"]
    assert "finished the predecessor partial file" in trace["notes"]


def test_a_role_without_a_record_is_reported_as_unrecorded(tmp_path: Path) -> None:
    programme = tmp_path / "99_demo_gp"
    programme.mkdir()
    _costs(tmp_path, [_worker("99_demo_gp", "A1", "sonnet-5.5 high", 1)])
    trace = assemble_and_run.normalise_trace({"agent_role": "x"}, programme, "phase_a_causal.json", 1)
    assert trace["model_id"] == "unrecorded"
    assert "no measured worker record" in trace["notes"]

    bare = tmp_path / "bare" / "97_demo_gp"
    bare.mkdir(parents=True)
    trace = assemble_and_run.normalise_trace({"agent_role": "x"}, bare, "phase_a_causal.json", 1)
    assert trace["model_id"] == "unrecorded"
