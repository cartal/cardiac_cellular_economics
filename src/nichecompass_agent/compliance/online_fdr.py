"""Persistent online-FDR and e-value alpha-wealth ledger.

Tracks every hypothesis test and iterative revision cycle across runs so that
adaptive hypothesis testing cannot silently inflate false discovery rates.
Implements a conservative alpha-spending schedule (gamma_t = 6 / (pi^2 * t^2))
with wealth replenishment on rejection (LORD-style) and optional e-value tracking.
"""

from __future__ import annotations

import json
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class OnlineFDRLedger:
    """Append-only JSON ledger tracking online-FDR alpha wealth across tests."""

    def __init__(self, ledger_path: str | Path, initial_alpha: float = 0.05) -> None:
        self.ledger_path = Path(ledger_path)
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        self.initial_alpha = initial_alpha
        self.data = self._load_or_init()

    def _load_or_init(self) -> dict[str, Any]:
        if self.ledger_path.exists():
            loaded: dict[str, Any] = json.loads(self.ledger_path.read_text(encoding="utf-8"))
            return loaded
        return {
            "policy": "LORD_online_alpha_spending",
            "initial_alpha": self.initial_alpha,
            "current_wealth": self.initial_alpha / 2.0,
            "total_tests": 0,
            "total_discoveries": 0,
            "entries": [],
        }

    def record_test(
        self,
        spec_sha256: str,
        programme_name: str,
        empirical_p_value: float,
        revision_number: int = 0,
    ) -> dict[str, Any]:
        """Allocate alpha_t for the next test, evaluate rejection, and persist ledger."""
        t = int(self.data["total_tests"]) + 1
        wealth = float(self.data["current_wealth"])
        gamma_t = 6.0 / (math.pi**2 * (t**2))
        alpha_t = min(wealth, self.initial_alpha * gamma_t)
        rejected = empirical_p_value <= alpha_t

        # Update wealth: spend alpha_t; replenish half of initial_alpha on discovery
        new_wealth = max(0.0, wealth - alpha_t + (0.5 * self.initial_alpha if rejected else 0.0))
        e_value = round(min(1e6, 1.0 / max(empirical_p_value, 1e-12)), 2)

        entry = {
            "test_index": t,
            "timestamp_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            "spec_sha256": spec_sha256,
            "programme_name": programme_name,
            "revision_number": revision_number,
            "empirical_p_value": empirical_p_value,
            "allocated_alpha_t": round(alpha_t, 6),
            "e_value_proxy": e_value,
            "rejected_null": rejected,
            "remaining_wealth": round(new_wealth, 6),
        }

        self.data["total_tests"] = t
        self.data["current_wealth"] = round(new_wealth, 6)
        if rejected:
            self.data["total_discoveries"] = int(self.data["total_discoveries"]) + 1
        self.data["entries"].append(entry)

        self.ledger_path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")
        return entry
