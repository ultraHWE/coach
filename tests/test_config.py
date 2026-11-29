"""coach check-config: role listing, key yes/no, grader-family refusal, coach.yaml checks."""

from __future__ import annotations

import os
import subprocess
import sys

import yaml

from coachkit.config import check_config, role_statuses


def _set_grader(workspace, provider: str, model: str = "some-model", family: str | None = None):
    cfg = yaml.safe_load(workspace.config_models.read_text(encoding="utf-8"))
    cfg["roles"]["grader"] = {"provider": provider, "model": model, "samples": 3}
    if family:
        cfg["roles"]["grader"]["family"] = family
    workspace.config_models.write_text(yaml.safe_dump(cfg), encoding="utf-8")


def test_lists_every_role_with_key_status(workspace, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "x")
    statuses = {s.role: s for s in role_statuses(workspace)}
    assert set(statuses) >= {"tutor", "prober", "researcher", "grader"}
    assert statuses["tutor"].key_set is None  # runner: no key needed
    assert statuses["grader"].key_set is True
    monkeypatch.delenv("GEMINI_API_KEY")
    assert {s.role: s for s in role_statuses(workspace)}["grader"].key_set is False


def test_placeholder_model_is_a_problem(workspace, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "x")
    _set_grader(workspace, "gemini", "FILL_IN_EXACT_MODEL_ID")
    _, problems = check_config(workspace)
    assert any("not filled in" in p for p in problems)


def test_grader_on_tutor_family_refused(workspace, monkeypatch):
    monkeypatch.setenv("COACH_ANTHROPIC_API_KEY", "x")
    _set_grader(workspace, "anthropic", "claude-something")
    _, problems = check_config(workspace)
    assert any("tutor's model family (anthropic)" in p for p in problems)


def test_openrouter_family_from_model_prefix(workspace, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "x")
    _set_grader(workspace, "openrouter", "anthropic/claude-x")
    _, problems = check_config(workspace)
    assert any("model family (anthropic)" in p for p in problems)
    _set_grader(workspace, "openrouter", "google/gemini-x")
    statuses, problems = check_config(workspace)
    assert {s.role: s for s in statuses}["grader"].family == "google"
    assert problems == []


def test_ollama_needs_no_key_but_family_must_differ(workspace):
    _set_grader(workspace, "ollama", "qwen3:8b", family="qwen")
    statuses, problems = check_config(workspace)
    assert {s.role: s for s in statuses}["grader"].key_set is None
    assert problems == []


def test_missing_key_reported_without_value(workspace, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    _set_grader(workspace, "gemini", "gemini-x")
    _, problems = check_config(workspace)
    assert any("GEMINI_API_KEY is not set" in p for p in problems)


def test_coach_yaml_checked(workspace, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "x")
    _set_grader(workspace, "gemini", "gemini-x")
    cfg = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    del cfg["session"]["minutes"]
    cfg["scheduler"]["desired_retention"] = 0.5  # below the floor
    workspace.config_coach.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    _, problems = check_config(workspace)
    assert any("session.minutes is missing" in p for p in problems)
    assert any("desired_retention" in p for p in problems)


def test_cli_exit_codes_and_table(workspace, monkeypatch):
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root), "GEMINI_API_KEY": "x"}
    _set_grader(workspace, "gemini", "FILL_IN_EXACT_MODEL_ID")

    def run():
        return subprocess.run(
            [sys.executable, "-m", "coachkit.cli", "check-config"],
            capture_output=True,
            text=True,
            env=env,
            cwd=workspace.root,
            check=False,
        )

    r = run()
    assert r.returncode == 1 and "not filled in" in r.stdout
    for role in ("tutor", "prober", "researcher", "grader"):
        assert role in r.stdout
    assert "x" not in r.stdout.split("key")[-1].split()  # the key value is never printed
    _set_grader(workspace, "gemini", "gemini-x")
    r = run()
    assert r.returncode == 0 and "config ok" in r.stdout
    assert "session: 15 min cap" in r.stdout
