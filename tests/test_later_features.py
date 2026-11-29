"""run-tests, handson, difficulty calibration, equations flag, app.host, mobile CSS."""

from __future__ import annotations

import json
import os
import subprocess
import sys

from conftest import attempt_for, write_concept, write_json
from fastapi.testclient import TestClient

from coachkit import calibration, handson, runtests
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "key point one", "axes": {"accuracy": 1, "mechanism": 1}}]


def test_run_tests_cases_and_pytest(workspace):
    sol = workspace.root / "two_sum.py"
    sol.write_text(
        "def two_sum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        if target - n in seen:\n            return [seen[target - n], i]\n        seen[n] = i\n    return None\n",
        encoding="utf-8",
    )
    cases = workspace.root / "cases.json"
    cases.write_text(
        json.dumps(
            {
                "function": "two_sum",
                "cases": [
                    {"args": [[2, 7, 11, 15], 9], "expected": [0, 1]},
                    {"args": [[3, 3], 6], "expected": [0, 1]},
                    {"args": [[1, 2], 7], "expected": [9, 9]},
                ],
            }
        ),
        encoding="utf-8",
    )
    result = runtests.run_cases(sol, cases)
    assert result["passed"] == 2 and result["total"] == 3 and not result["results"][2]["passed"]
    out = runtests.write_result(sol, result)
    assert (
        out.name == "two_sum.tests.json"
        and json.loads(out.read_text(encoding="utf-8"))["function"] == "two_sum"
    )
    lines = runtests.summary_lines(result, out, workspace)
    assert lines[0].startswith("2 of 3 cases passed") and "case 3" in lines[1]
    bad = workspace.root / "broken.py"
    bad.write_text("def x(:\n", encoding="utf-8")
    assert "does not import" in runtests.run_cases(bad, cases)["error"]
    slow = workspace.root / "slow.py"
    slow.write_text("def two_sum(nums, target):\n    while True:\n        pass\n", encoding="utf-8")
    assert runtests.run_cases(slow, cases, timeout=2)["timed_out"]
    tests = workspace.root / "test_two_sum.py"
    tests.write_text(
        "from two_sum import two_sum\n\ndef test_ok():\n    assert two_sum([2, 7], 9) == [0, 1]\n\ndef test_bad():\n    assert two_sum([1], 5) == [0]\n",
        encoding="utf-8",
    )
    result = runtests.run_pytest(sol, tests)
    assert result["passed"] == 1 and result["failed"] == 1
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "run-tests", "two_sum.py", "--cases", "cases.json"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1 and "2 of 3 cases passed" in r.stdout
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "run-tests", "two_sum.py"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1 and "--cases" in r.stderr and "Traceback" not in r.stderr


def test_handson_runs_a_command_and_keeps_the_output(workspace):
    record = handson.run_command(workspace, f'"{sys.executable}" -c "print(42)"', timeout=30)
    assert record["exit"] == 0 and "42" in record["stdout"] and record["where"] == "local"
    saved = json.loads((workspace.inbox / "handson.json").read_text(encoding="utf-8"))
    assert saved["command"].endswith('"print(42)"') and saved["ran_at"]
    try:
        handson.run_command(workspace, "echo hi", target="nowhere")
        raise AssertionError("expected HandsOnError")
    except handson.HandsOnError as e:
        assert "nowhere" in str(e)
    try:
        handson.run_command(workspace, "definitely-not-a-program-xyz")
        raise AssertionError("expected HandsOnError")
    except handson.HandsOnError as e:
        assert "not found" in str(e)


def test_difficulty_calibration_stamps_and_groups(workspace):
    write_concept(workspace, "a", "A", C)
    for i, (lens, outcome) in enumerate(
        [
            ("scenario", "fail"),
            ("scenario", "fail"),
            ("scenario", "solid"),
            ("why_not", "solid"),
            ("why_not", "complete"),
            ("why_not", "solid"),
        ]
    ):
        a = attempt_for(
            "a", "key point one", criteria_ids=["c1"], when=f"2026-10-0{i + 1}T09:00:00+00:00"
        )
        a["prompt"]["lens"] = lens
        a["grading"] = {
            "criteria_version": 1,
            "rubric_version": 1,
            "marks": [{"id": "c1", "mark": "present", "quote": "key point one"}],
            "samples": [],
            "low_confidence": False,
        }
        a["scores"] = {
            "accuracy": 3 if outcome != "fail" else 1,
            "mechanism": 2,
            "structure": 2,
            "transfer": 2,
            "overall": 0.7,
            "outcome": outcome,
            "fsrs_rating": "good",
        }
        write_json(workspace.attempts / f"2026-10-0{i + 1}" / "09-00-00-a.json", a)
    rates = calibration.pass_rates(workspace)
    assert (
        rates["lens"]["scenario"]["pass_rate"] == 0.333
        and rates["lens"]["why_not"]["pass_rate"] == 1.0
    )
    assert (
        calibration.difficulty_of(workspace, "scenario") == "hard"
        and calibration.difficulty_of(workspace, "why_not") == "easy"
    )
    assert calibration.difficulty_of(workspace, "teach_back") == "unknown"
    a = attempt_for("a", "x", criteria_ids=["c1"])
    a["prompt"]["lens"] = "scenario"
    assert calibration.stamp(workspace, a) == "hard" and a["prompt"]["difficulty"] == "hard"
    page = TestClient(create_app(workspace, Lifetime())).get("/trends").text
    assert "By question difficulty" in page and "scenario: 33% of 3" in page


def test_equations_flag_mobile_css_and_host_setting(workspace):
    write_concept(workspace, "a", "A", C)
    text = (
        (workspace.concepts / "a.md")
        .read_text(encoding="utf-8")
        .replace("A definition.", "A definition with $E = mc^2$ inside.")
    )
    (workspace.concepts / "a.md").write_text(text, encoding="utf-8")
    client = TestClient(create_app(workspace, Lifetime()))
    assert "katex" in client.get("/concepts/a").text
    assert "katex" not in client.get("/misconceptions").text
    css = client.get("/static/style.css").text
    assert "@media (max-width: 720px)" in css
    assert "host: 127.0.0.1" in workspace.config_coach.read_text(encoding="utf-8")
