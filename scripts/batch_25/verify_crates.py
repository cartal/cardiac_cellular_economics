"""Verify every RO-Crate in the batch against the files it describes.

For each programme this recomputes the SHA-256 of every file that the crate lists and
compares it with the digest that the crate recorded. Two of the listed files do not sit
in the programme folder:

* the input fixture lives in data/batch_25/;
* the online-FDR ledger is one shared, append-only file. Each crate recorded the digest of
  the ledger as it stood when that programme was adjudicated, so the check rebuilds the
  ledger after test k from the first k entries of the final ledger, with the writer's own
  serialisation, and compares that. A ledger that had been edited, reordered or rebuilt
  after the crates were written would fail this check.

It also re-seals the specification (canonical SHA-256 recomputed from the sealed file by the
package) and checks that the specification, the dossier, the crate and the ledger entry all
carry the same digest.

Usage: uv run python scripts/batch_25/verify_crates.py [--out output/batch_25/crate_verification.json]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

from nichecompass_agent.schemas import PreRegisteredTestSpec

ROOT = Path(__file__).resolve().parents[2]
import os
RUN_SET = os.environ.get("NC_RUN_SET", "batch_25")
BATCH = Path(os.environ.get("NC_BATCH_DIR") or ROOT / "output" / RUN_SET)
DATA = Path(os.environ.get("NC_DATA_DIR") or ROOT / "data" / RUN_SET)
LEDGER = BATCH / "online_fdr_ledger.json"


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def ledger_after(ledger: dict, tests: int) -> bytes:
    """The ledger file as OnlineFDRLedger.record_test wrote it after `tests` tests."""
    entries = ledger["entries"][:tests]
    state = {
        "policy": ledger["policy"],
        "initial_alpha": ledger["initial_alpha"],
        "current_wealth": entries[-1]["remaining_wealth"] if entries else ledger["initial_alpha"] / 2.0,
        "total_tests": len(entries),
        "total_discoveries": sum(1 for entry in entries if entry["rejected_null"]),
        "entries": entries,
    }
    return json.dumps(state, indent=2).encode("utf-8")


def verify_programme(pid: str, ledger: dict) -> dict:
    folder = BATCH / pid
    crate = json.loads((folder / "ro-crate-metadata.json").read_text(encoding="utf-8"))
    graph = crate["@graph"]
    files = [node for node in graph if node.get("@type") == "File" and "sha256" in node]
    action = next(node for node in graph if node.get("@id") == "#workflow-execution")
    dataset = next(node for node in graph if node.get("@id") == "./")
    dossier = json.loads((folder / "dossier.json").read_text(encoding="utf-8"))

    spec = PreRegisteredTestSpec.model_validate_json((folder / "pre_registered_spec.json").read_text(encoding="utf-8"))
    digest = spec.canonical_sha256
    entry = next((e for e in ledger["entries"] if e["spec_sha256"] == digest), None)
    spec_check = {
        "recomputed_matches_sealed": spec.verify_hash(),
        "dossier_matches": dossier["pre_registration_sha256"] == digest,
        "crate_matches": action.get("preRegistrationSha256") == digest,
        "ledger_entry_matches": entry is not None,
        "ledger_test_index": entry["test_index"] if entry else None,
        "sha256": digest,
    }

    checks = []
    for node in files:
        file_id, expected = node["@id"], node["sha256"]
        detail = ""
        if file_id == "online_fdr_ledger.json":
            test_index = spec_check["ledger_test_index"] or 0
            actual, matched = "", None
            for tests in (test_index, test_index - 1):
                candidate = sha256_bytes(ledger_after(ledger, tests))
                if candidate == expected:
                    actual, matched = candidate, tests
                    break
            if matched is None:
                actual = sha256_bytes(ledger_after(ledger, test_index))
            ok = matched is not None
            detail = f"ledger as it stood after test {matched}" if ok else "no ledger prefix matches"
        else:
            path = DATA / file_id if file_id == f"{pid}.json" else folder / file_id
            if not path.exists():
                actual, ok, detail = "", False, f"{path.name} is missing"
            else:
                actual = sha256_bytes(path.read_bytes())
                ok = actual == expected
        checks.append({"file": file_id, "expected": expected, "actual": actual, "ok": ok, "detail": detail})

    listed = {part["@id"] for part in dataset["hasPart"]}
    described = {node["@id"] for node in files}
    manifest_complete = listed == described
    return {
        "programme": pid,
        "files_checked": len(checks),
        "files_ok": sum(1 for check in checks if check["ok"]),
        "manifest_complete": manifest_complete,
        "spec": spec_check,
        "declared_ro_crate_version": crate["@context"].rsplit("/crate/", 1)[-1].split("/", 1)[0],
        "ok": all(check["ok"] for check in checks) and manifest_complete and all(
            value for key, value in spec_check.items() if key.endswith("matches") or key.endswith("sealed")
        ),
        "checks": checks,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", default=str(BATCH / "crate_verification.json"))
    args = parser.parse_args()

    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    programmes = sorted(path.name for path in BATCH.iterdir() if path.is_dir() and (path / "ro-crate-metadata.json").exists())
    results = [verify_programme(pid, ledger) for pid in programmes]
    failing = [r["programme"] for r in results if not r["ok"]]
    summary = {
        "verified_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "programmes": len(results),
        "programmes_ok": len(results) - len(failing),
        "files_checked": sum(r["files_checked"] for r in results),
        "files_ok": sum(r["files_ok"] for r in results),
        "failing": failing,
        "declared_ro_crate_versions": sorted({r["declared_ro_crate_version"] for r in results}),
        "ledger_final_sha256": sha256_bytes(LEDGER.read_bytes()),
        "results": results,
    }
    Path(args.out).write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, indent=1))
    for result in results:
        mark = "ok " if result["ok"] else "FAIL"
        print(f"{mark} {result['programme']} files {result['files_ok']}/{result['files_checked']} "
              f"spec test {result['spec']['ledger_test_index']}")
    if failing:
        sys.exit(1)


if __name__ == "__main__":
    main()
