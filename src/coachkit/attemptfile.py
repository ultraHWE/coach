"""Reading and writing attempt records from the scripts.

Scripts add fields to an attempt the agent wrote (marks, scores, metrics). A write goes to a
temporary file first, is validated against the schema, and only then replaces the record, so a
script can never leave an invalid attempt behind.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from .paths import Paths
from .validate import validate_file


class AttemptError(Exception):
    pass


def resolve(paths: Paths, given: str) -> Path:
    file = Path(given)
    if not file.is_absolute():
        file = paths.root / file
    if not file.is_file():
        raise AttemptError(f"no such attempt file: {given}")
    return file


def load(paths: Paths, given: str) -> tuple[Path, dict]:
    file = resolve(paths, given)
    try:
        data = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise AttemptError(f"{given} is not readable JSON: {e}") from e
    if not isinstance(data, dict):
        raise AttemptError(f"{given} is not a JSON object")
    problems = validate_file(paths, file)
    if problems:
        raise AttemptError(f"{given} does not match the attempt schema: " + "; ".join(problems))
    return file, data


def save(paths: Paths, file: Path, data: dict) -> None:
    tmp = file.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # Validate the temporary content as if it were the record (path rules go by folder and suffix).
    probe = file.parent / f"{file.stem}.validating.json"
    os.replace(tmp, probe)
    try:
        problems = validate_file(paths, probe)
        if problems:
            raise AttemptError("refusing to write an invalid attempt: " + "; ".join(problems))
        os.replace(probe, file)
    finally:
        if probe.exists():
            probe.unlink()
