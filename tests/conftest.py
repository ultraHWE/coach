"""Shared fixtures: a throwaway copy of the workspace's contract files, and valid sample records."""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

import pytest
import yaml

from coachkit.paths import Paths

REAL_ROOT = Path(__file__).resolve().parents[1]

# Session turns run in the background in the app; in tests the request waits for the turn to end,
# so the next line of a test sees its result.
os.environ["COACH_TURN_WAIT"] = "60"


@pytest.fixture
def workspace(tmp_path: Path) -> Paths:
    """A temporary workspace with the real schemas, coach files and config, and empty record dirs."""
    for d in ("schema", "coach", "config"):
        shutil.copytree(REAL_ROOT / d, tmp_path / d)
    (tmp_path / "CLAUDE.md").write_text("# test workspace\n", encoding="utf-8")
    # tests never depend on the user's grader choice (a local model would be called for real):
    # the copied config points the grader at a hosted provider with the placeholder model id
    models = tmp_path / "config" / "models.yaml"
    cfg = yaml.safe_load(models.read_text(encoding="utf-8"))
    cfg["roles"]["grader"] = {"provider": "gemini", "model": "FILL_IN_EXACT_MODEL_ID", "samples": 3}
    for role in ("tutor", "prober", "researcher"):  # no model is ever reached in tests
        cfg["roles"][role] = {"provider": "claude-code", "model": "session"}
    models.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    # ...and the claude program is never found, so claude-cli roles and jobs fail plainly
    coach_cfg = tmp_path / "config" / "coach.yaml"
    settings = yaml.safe_load(coach_cfg.read_text(encoding="utf-8"))
    settings.setdefault("app", {})["claude_command"] = str(tmp_path / "no-claude-in-tests.exe")
    coach_cfg.write_text(yaml.safe_dump(settings), encoding="utf-8")
    for d in ("concepts", "attempts", "sessions", "inbox"):
        (tmp_path / d).mkdir()
    return Paths(root=tmp_path)


def valid_attempt() -> dict:
    return {
        "id": "2026-10-12T09-00-00-tls-handshake",
        "timestamp": "2026-10-12T09:00:00+00:00",
        "session": "sessions/2026-10-12.md",
        "item_type": "concept",
        "slug": "tls-handshake",
        "mode": "review",
        "cold": True,
        "confidence": {"rating": 3, "when": "cold"},
        "prompt": {
            "text": "Why is the session key symmetric, when both sides already have public keys?",
            "lens": "why",
            "audience": "peer",
            "gate_passed": True,
            "criteria_ids": ["c1", "c3"],
        },
        "transcript": [
            {
                "role": "answer",
                "text": "Public key operations are slow, so after the handshake both sides use a shared symmetric key.",
                "input": "typed",
            },
            {
                "role": "probe",
                "text": "What happens, step by step, when the client sends its first encrypted record?",
            },
            {
                "role": "answer",
                "text": "It encrypts with the session key derived during the handshake.",
                "input": "typed",
            },
        ],
        "grading": {
            "criteria_version": 1,
            "rubric_version": 1,
            "marks": [
                {
                    "id": "c1",
                    "mark": "absent",
                    "quote": None,
                    "note": "problem statement not given",
                },
                {
                    "id": "c3",
                    "mark": "present",
                    "quote": "Public key operations are slow, so after the handshake both sides use a shared symmetric key.",
                    "agreement": 1.0,
                },
            ],
            "must_not_hits": [],
            "gaps": [{"criterion": "c1", "type": "missing_fact", "confident_wrong": False}],
            "samples": [{"raw": "sample 1"}, {"raw": "sample 2"}, {"raw": "sample 3"}],
            "low_confidence": False,
            "grader_confidence": "high",
        },
        "scores": {
            "accuracy": 3,
            "mechanism": 2,
            "structure": 2,
            "transfer": 2,
            "overall": 0.8,
            "outcome": "solid",
            "fsrs_rating": "good",
        },
        "feedback": {
            "top": ["You did not state the problem the handshake solves."],
            "sections": {},
        },
        "models": {"tutor": "claude-code:session", "grader": "gemini:example-model"},
    }


def valid_concept_md() -> str:
    return """---
slug: tls-handshake
name: TLS handshake
subjects: [networking-and-security]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
requires: ["[[Public key cryptography]]"]
criteria_version: 1
criteria:
  - id: c1
    text: "States the problem: two parties with no shared secret need a private, authenticated channel"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/networking-and-security/rfc8446.md
    source_confidence: solid
  - id: m1
    text: "Claims the server decrypts with its public key"
    axes: {accuracy: 1}
    must_not: true
    source: sources/networking-and-security/pkc-basics.md
    source_confidence: solid
---

# TLS handshake

Definition.
"""


def valid_session_md() -> str:
    return """---
date: 2026-10-12
minutes: 14
items:
  - {key: tls-handshake, attempt: attempts/2026-10-12/09-00-00-tls-handshake.json, outcome: solid}
next: "Start with the public-key-cryptography gap."
---

Covered TLS handshake.
"""


def write_json(path: Path, data: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return path


def write_concept(
    workspace,
    slug: str,
    name: str,
    criteria: list[dict],
    *,
    requires: list[str] = (),
    neighbour: list[str] = (),
    confirmed: bool = True,
    subjects: list[str] = ("osi-model",),
    kind: str = "component",
) -> Path:
    """A concept file from a short description. Each criterion: {id, text, axes, must_not?}."""
    lines = [
        "---",
        f"slug: {slug}",
        f'name: "{name}"',
        f"subjects: [{', '.join(subjects)}]",
        f"kind: {kind}",
        "layer: black_box",
        "state: unseen",
        f"confirmed: {'true' if confirmed else 'false'}",
        "source_confidence: solid",
        "requires: [" + ", ".join(f'"[[{r}]]"' for r in requires) + "]",
        "neighbour: [" + ", ".join(f'"[[{n}]]"' for n in neighbour) + "]",
        "criteria_version: 1",
        "criteria:",
    ]
    for c in criteria:
        axes = ", ".join(f"{k}: {v}" for k, v in c.get("axes", {"accuracy": 1}).items())
        lines += [
            f"  - id: {c['id']}",
            f'    text: "{c["text"]}"',
            f"    axes: {{{axes}}}",
            f"    must_not: {'true' if c.get('must_not') else 'false'}",
            f"    source: {c.get('source', 'sources/test/source.md')}",
            f"    source_confidence: {c.get('source_confidence', 'solid')}",
        ]
    lines += ["---", "", f"# {name}", "", f"{name} definition.", ""]
    file = workspace.concepts / f"{slug}.md"
    file.write_text(chr(10).join(lines), encoding="utf-8")
    return file


def write_links(workspace, rows: list[tuple[str, str, str]]) -> None:
    """rows: (from, type, to), all confirmed."""
    lines = ["links:"]
    for i, (src, typ, dst) in enumerate(rows, 1):
        lines.append(
            f"  - {{id: l{i}, from: {src}, to: {dst}, type: {typ}, justification: 'test', "
            f"confirmed: true, created: '2026-10-01'}}"
        )
    workspace.links.write_text(chr(10).join(lines) + chr(10), encoding="utf-8")


def set_offline_grader(workspace, samples: int = 3) -> None:
    import yaml

    cfg = yaml.safe_load(workspace.config_models.read_text(encoding="utf-8"))
    cfg["roles"]["grader"] = {
        "provider": "offline",
        "model": "keyword-v1",
        "samples": samples,
        "temperature": 0,
    }
    workspace.config_models.write_text(yaml.safe_dump(cfg), encoding="utf-8")


def attempt_for(
    slug: str,
    answer: str,
    *,
    criteria_ids: list[str],
    cold: bool = True,
    when: str = "2026-10-12T09:00:00+00:00",
    attempt_id: str | None = None,
    probes: list[tuple[str, str]] = (),
) -> dict:
    transcript = [{"role": "answer", "text": answer, "input": "typed"}]
    for q, a in probes:
        transcript += [
            {"role": "probe", "text": q},
            {"role": "answer", "text": a, "input": "typed"},
        ]
    data = {
        "id": attempt_id or f"{when[:10]}T{when[11:19].replace(':', '-')}-{slug}",
        "timestamp": when,
        "item_type": "concept",
        "slug": slug,
        "mode": "review",
        "cold": cold,
        "confidence": {"rating": 4, "when": "cold" if cold else "immediate"},
        "prompt": {
            "text": f"Explain {slug}.",
            "lens": "why",
            "gate_passed": True,
            "criteria_ids": criteria_ids,
        },
        "transcript": transcript,
        "models": {"tutor": "claude-code:session", "grader": "pending"},
    }
    if not cold:
        data["assisted_reason"] = "learn_step"
    return data
