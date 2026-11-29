"""coach validate: accepts valid records, rejects malformed ones, and the hook path works."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from conftest import valid_attempt, valid_concept_md, valid_session_md, write_json

from coachkit.validate import classify, validate_all, validate_file


def _attempt_path(ws) -> Path:
    return ws.attempts / "2026-10-12" / "09-00-00-tls-handshake.json"


def test_valid_attempt_accepted(workspace):
    f = write_json(_attempt_path(workspace), valid_attempt())
    assert validate_file(workspace, f) == []


def test_malformed_json_rejected(workspace):
    f = _attempt_path(workspace)
    f.parent.mkdir(parents=True)
    f.write_text('{"id": "x", "timestamp": ', encoding="utf-8")
    problems = validate_file(workspace, f)
    assert problems and problems[0].startswith("parse error")


def test_missing_required_field_rejected(workspace):
    a = valid_attempt()
    del a["transcript"]
    problems = validate_file(workspace, write_json(_attempt_path(workspace), a))
    assert any("transcript" in p for p in problems)


def test_bad_timestamp_rejected(workspace):
    a = valid_attempt()
    a["timestamp"] = "yesterday"
    problems = validate_file(workspace, write_json(_attempt_path(workspace), a))
    assert any("timestamp" in p for p in problems)


def test_awarded_mark_without_quote_rejected(workspace):
    """Brief: every grade point has a quote or says absent."""
    a = valid_attempt()
    a["grading"]["marks"][1]["quote"] = None
    problems = validate_file(workspace, write_json(_attempt_path(workspace), a))
    assert any("quote" in p for p in problems)


def test_assisted_needs_reason_and_vice_versa(workspace):
    a = valid_attempt()
    a["cold"] = False
    problems = validate_file(workspace, write_json(_attempt_path(workspace), a))
    assert any("assisted_reason" in p for p in problems)

    a = valid_attempt()
    a["assisted_reason"] = "show_me"  # but cold stays true
    problems = validate_file(workspace, write_json(_attempt_path(workspace), a))
    assert any("cold" in p for p in problems)

    a = valid_attempt()
    a["cold"] = False
    a["assisted_reason"] = "show_me"
    assert validate_file(workspace, write_json(_attempt_path(workspace), a)) == []


def test_unmarked_criterion_rejected(workspace):
    a = valid_attempt()
    a["grading"]["marks"].pop(0)  # c1 asked but not marked
    problems = validate_file(workspace, write_json(_attempt_path(workspace), a))
    assert any("c1" in p and "no mark" in p for p in problems)


def test_valid_concept_accepted(workspace):
    f = workspace.concepts / "tls-handshake.md"
    f.write_text(valid_concept_md(), encoding="utf-8")
    assert validate_file(workspace, f) == []


def test_concept_unknown_kind_and_slug_mismatch(workspace):
    f = workspace.concepts / "wrong-name.md"
    f.write_text(valid_concept_md().replace("kind: protocol", "kind: vibe"), encoding="utf-8")
    problems = validate_file(workspace, f)
    assert any("concept-kinds.yaml" in p for p in problems)
    assert any("does not match filename" in p for p in problems)


def test_concept_template_is_ignored(workspace):
    f = workspace.concepts / "_template.md"
    f.write_text("not a record", encoding="utf-8")
    assert validate_file(workspace, f) is None


def test_concept_duplicate_criterion_ids(workspace):
    f = workspace.concepts / "tls-handshake.md"
    f.write_text(valid_concept_md().replace("id: m1", "id: c1"), encoding="utf-8")
    assert any("more than once" in p for p in validate_file(workspace, f))


def test_links_and_misconceptions_and_schedule(workspace):
    workspace.links.write_text(
        "links:\n"
        "  - {from: tls-handshake, to: public-key-cryptography, type: requires, justification: 'needs it', confirmed: true}\n",
        encoding="utf-8",
    )
    assert validate_file(workspace, workspace.links) == []
    workspace.links.write_text(
        "links:\n  - {from: tls-handshake, to: tls-handshake, type: requires, justification: 'x', confirmed: false}\n",
        encoding="utf-8",
    )
    assert any("same concept" in p for p in validate_file(workspace, workspace.links))

    workspace.misconceptions.write_text(
        "misconceptions:\n"
        "  - {id: mc1, statement: 'server decrypts with public key', concept: tls-handshake, "
        "first_seen: a1, times_seen: 1, corrected: false}\n",
        encoding="utf-8",
    )
    assert validate_file(workspace, workspace.misconceptions) == []

    write_json(
        workspace.schedule,
        {
            "version": 1,
            "desired_retention": 0.87,
            "items": [
                {
                    "key": "tls-handshake",
                    "item_type": "concept",
                    "due": "2026-10-13T08:00:00+00:00",
                    "state": "new",
                }
            ],
        },
    )
    assert validate_file(workspace, workspace.schedule) == []
    write_json(workspace.schedule, {"version": 1, "desired_retention": 1.5, "items": []})
    assert any("desired_retention" in p for p in validate_file(workspace, workspace.schedule))


def test_session_summary(workspace):
    f = workspace.sessions / "2026-10-12.md"
    f.write_text(valid_session_md(), encoding="utf-8")
    assert validate_file(workspace, f) == []
    f2 = workspace.sessions / "2026-10-13.md"
    f2.write_text(valid_session_md(), encoding="utf-8")
    assert any("does not match filename" in p for p in validate_file(workspace, f2))


def test_non_records_are_ignored(workspace):
    assert classify(workspace, workspace.root / "docs" / "x.md") is None
    assert classify(workspace, workspace.inbox / "queue.json") is None
    assert classify(workspace, Path("C:/elsewhere/attempts/x.json")) is None


def test_validate_all_reports_only_bad(workspace):
    write_json(_attempt_path(workspace), valid_attempt())
    bad = write_json(workspace.attempts / "2026-10-12" / "bad.json", {"id": "only"})
    result = validate_all(workspace)
    assert list(result) == [bad.relative_to(workspace.root).as_posix()]


def _run_hook(workspace, file_path: str) -> subprocess.CompletedProcess:
    payload = json.dumps({"tool_name": "Write", "tool_input": {"file_path": file_path}})
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}
    return subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "validate", "--from-hook"],
        input=payload,
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )


def test_hook_exit_2_with_message_on_bad_record(workspace):
    bad = write_json(_attempt_path(workspace), {"id": "only"})
    r = _run_hook(workspace, str(bad))
    assert r.returncode == 2
    assert "does not match its schema" in r.stderr
    assert "schema/" in r.stderr


def test_hook_silent_on_good_record_non_record_and_missing_file(workspace):
    good = write_json(_attempt_path(workspace), valid_attempt())
    assert _run_hook(workspace, str(good)).returncode == 0
    other = workspace.root / "docs.md"
    other.write_text("free text", encoding="utf-8")
    assert _run_hook(workspace, str(other)).returncode == 0
    assert _run_hook(workspace, str(workspace.attempts / "gone.json")).returncode == 0
    # garbage on stdin never blocks the agent
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "validate", "--from-hook"],
        input="not json",
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "COACH_WORKSPACE": str(workspace.root)},
        cwd=workspace.root,
    )
    assert r.returncode == 0


def test_unquoted_yaml_dates_in_links_are_accepted(workspace):
    text = (
        "links:"
        + chr(10)
        + "  - {from: a, to: b, type: requires, justification: 'x', confirmed: true, created: 2026-10-12}"
        + chr(10)
    )
    workspace.links.write_text(text, encoding="utf-8")
    assert validate_file(workspace, workspace.links) == []
