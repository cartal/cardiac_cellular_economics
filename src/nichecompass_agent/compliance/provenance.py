"""Workflow Run RO-Crate 1.3 provenance bundler aligned with W3C PROV.

Packages the pre-registered SHA-256 specification hash alongside SHA-256 file
digests for all workflow inputs and generated artefacts into an auditable
ro-crate-metadata.json ledger.
"""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def sha256_file(path: str | Path) -> str:
    """Compute the SHA-256 hex digest of a file on disk."""
    file_path = Path(path)
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_ro_crate_metadata(
    output_dir: str | Path,
    fixture_path: str | Path,
    pre_registration_sha256: str,
    artefact_paths: dict[str, str],
    verdict: str,
    revision_count: int,
) -> Path:
    """Write a Workflow Run RO-Crate 1.3 JSON-LD provenance manifest."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    crate_path = out_dir / "ro-crate-metadata.json"

    now_utc = datetime.now(UTC).isoformat(timespec="seconds")
    input_file = Path(fixture_path)
    input_digest = sha256_file(input_file) if input_file.exists() else ""

    file_entities: list[dict[str, Any]] = [
        {
            "@id": input_file.name,
            "@type": "File",
            "name": "NicheCompass Aggregate Input Fixture",
            "sha256": input_digest,
        }
    ]
    has_part: list[dict[str, str]] = [{"@id": input_file.name}]

    for label, path_str in artefact_paths.items():
        p = Path(path_str)
        if not p.exists():
            continue
        file_entities.append(
            {
                "@id": p.name,
                "@type": "File",
                "name": label,
                "sha256": sha256_file(p),
            }
        )
        has_part.append({"@id": p.name})

    crate: dict[str, Any] = {
        "@context": "https://w3id.org/ro/crate/1.1/context",
        "@graph": [
            {
                "@type": "CreativeWork",
                "@id": "ro-crate-metadata.json",
                "conformsTo": [
                    {"@id": "https://w3id.org/ro/crate/1.1"},
                    {"@id": "https://w3id.org/ro/wfrun/provenance/0.6"},
                ],
                "about": {"@id": "./"},
            },
            {
                "@id": "./",
                "@type": "Dataset",
                "name": "NicheCompass Mechanistic Target Discovery Run",
                "datePublished": now_utc,
                "hasPart": has_part,
            },
            {
                "@id": "#workflow-execution",
                "@type": "CreateAction",
                "name": "NicheCompass Falsifiable Agentic Adjudication",
                "endTime": now_utc,
                "actionStatus": "CompletedActionStatus",
                "preRegistrationSha256": pre_registration_sha256,
                "adjudicationVerdict": verdict,
                "revisionCycles": revision_count,
                "object": [{"@id": input_file.name}],
                "result": [{"@id": Path(v).name} for v in artefact_paths.values() if Path(v).exists()],
            },
            *file_entities,
        ],
    }

    crate_path.write_text(json.dumps(crate, indent=2), encoding="utf-8")
    return crate_path
