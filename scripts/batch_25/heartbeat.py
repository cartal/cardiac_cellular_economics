"""One-line progress heartbeat from a research worker.

Usage: python3 scripts/batch_25/heartbeat.py <programme_dir> <role> <state> [claims] [note]

role   A1, A2, A3 or B
state  searching, reading, extracting, writing or done
Costs a worker one short shell call. The dashboard shows the latest line per role.
"""

import json
import sys
from datetime import UTC, datetime
from pathlib import Path

directory, role, state = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
claims = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4].isdigit() else None
note = sys.argv[5] if len(sys.argv) > 5 else ""
with (directory / "progress.jsonl").open("a", encoding="utf-8") as handle:
    handle.write(json.dumps({
        "t": datetime.now(UTC).strftime("%H:%M:%SZ"), "role": role, "state": state,
        "claims": claims, "note": note[:80]}) + "\n")
