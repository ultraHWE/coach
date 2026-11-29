"""Failing gracefully: a missing key, a missing or broken config file, a broken record or a bug
produce a clear message and never a traceback or a bare 500."""

from __future__ import annotations

import os
import subprocess
import sys

from fastapi.testclient import TestClient

from coachkit import cli
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app
from coachkit.config import check_config


def test_missing_models_yaml_is_a_problem_not_a_crash(workspace):
    workspace.config_models.unlink()
    statuses, problems = check_config(workspace)
    assert statuses == [] and any("missing" in p for p in problems)


def test_broken_models_yaml_is_a_problem_not_a_crash(workspace):
    workspace.config_models.write_text("roles: [not, a, mapping\n", encoding="utf-8")
    _, problems = check_config(workspace)
    assert any("cannot be read" in p for p in problems)


def test_unknown_provider_is_a_problem_not_an_exit(workspace):
    workspace.config_models.write_text(
        "providers: {}\nroles:\n  tutor: {provider: nowhere, model: x}\n", encoding="utf-8"
    )
    _, problems = check_config(workspace)
    assert any("unknown provider" in p for p in problems)


def test_missing_key_is_named_without_its_value(workspace, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    env = {k: v for k, v in os.environ.items() if k != "GEMINI_API_KEY"}
    env["COACH_WORKSPACE"] = str(workspace.root)
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "check-config"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1
    assert "GEMINI_API_KEY is not set" in r.stdout
    assert "Traceback" not in r.stderr


def test_cli_reports_a_bug_in_one_line(monkeypatch, capsys):
    def boom(args):
        raise RuntimeError("something unexpected")

    monkeypatch.setattr(cli, "cmd_graph", boom)
    monkeypatch.delenv("COACH_DEBUG", raising=False)
    parser = cli.build_parser()
    monkeypatch.setattr(cli, "build_parser", lambda: parser)
    for action in parser._subparsers._group_actions[0].choices.values():
        if action.get_default("func") is cli.cmd_graph or action.prog.endswith("graph"):
            action.set_defaults(func=boom)
    rc = cli.main(["graph", "check"])
    err = capsys.readouterr().err
    assert rc == 1
    assert "RuntimeError: something unexpected" in err and "COACH_DEBUG" in err
    assert "Traceback" not in err


def test_outside_a_workspace_is_a_clear_message(tmp_path):
    env = {k: v for k, v in os.environ.items() if k != "COACH_WORKSPACE"}
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "validate"],
        capture_output=True,
        text=True,
        env=env,
        cwd=tmp_path,
        check=False,
    )
    assert r.returncode != 0
    assert "not inside a coach workspace" in r.stderr
    assert "Traceback" not in r.stderr


def test_app_runs_with_a_broken_coach_yaml_and_says_so(workspace):
    workspace.config_coach.write_text("session: [broken\n", encoding="utf-8")
    client = TestClient(create_app(workspace, Lifetime()))
    for path in ("/", "/concepts", "/attempts"):
        page = client.get(path)
        assert page.status_code == 200, path
        assert "config/coach.yaml could not be read" in page.text


def test_app_shows_an_error_page_instead_of_a_bare_500(workspace, monkeypatch):
    from coachkit.app.screens import attempts as attempts_screen

    def boom(*args, **kwargs):
        raise RuntimeError("records exploded")

    monkeypatch.setattr(attempts_screen.records, "list_attempts", boom)
    client = TestClient(create_app(workspace, Lifetime()), raise_server_exceptions=False)
    page = client.get("/attempts")
    assert page.status_code == 500
    assert "Something went wrong" in page.text and "records exploded" in page.text
    assert client.get("/concepts").status_code == 200  # the rest of the app still works


def test_broken_records_show_a_note_not_an_error(workspace):
    (workspace.concepts / "broken.md").write_text("---\n: : not yaml\n---\n", encoding="utf-8")
    workspace.links.write_text("links: [\n", encoding="utf-8")
    workspace.schedule.write_text("{", encoding="utf-8")
    client = TestClient(create_app(workspace, Lifetime()))
    assert "unreadable" in client.get("/concepts").text
    assert client.get("/graph").status_code == 200
    assert client.get("/").status_code == 200


def test_parsed_files_are_cached_until_they_change(workspace):
    from conftest import write_concept

    from coachkit import records

    write_concept(workspace, "cache-me", "Cache me", [])
    path = workspace.concepts / "cache-me.md"
    first = records.load_concept(path)
    assert records.load_concept(path) is first
    text = path.read_text(encoding="utf-8").replace("Cache me", "Cache me again")
    path.write_text(text, encoding="utf-8")
    import os

    os.utime(path, (1, 1))  # a different stamp even on coarse clocks
    second = records.load_concept(path)
    assert second is not first and second.name == "Cache me again"
