"""`coach run-tests`: run a solution against test cases, so a Defend attempt's correctness and
complexity claims rest on evidence rather than on the user's word (brief: "running my LeetCode
solutions against tests", after version 1).

Two ways to give the cases:
  --cases cases.json   {"function": "two_sum",
                        "cases": [{"args": [[2,7,11,15], 9], "expected": [0,1]}, ...]}
  --tests test_x.py    a pytest file next to the solution
The solution runs in a separate process with a timeout; the result (pass/fail per case, the
error text, wall time) is written beside the solution as {name}.tests.json and printed. The agent
copies it into the attempt's `work.tests` so the grader can see it.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

from .paths import Paths

RUNNER = r"""
import importlib.util, json, sys, time, traceback
solution, cases_file = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("solution", solution)
mod = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(mod)
except Exception:
    print(json.dumps({"error": "the solution does not import:\n" + traceback.format_exc()}))
    sys.exit(0)
spec_cases = json.load(open(cases_file, encoding="utf-8"))
name = spec_cases["function"]
fn = getattr(mod, name, None)
if fn is None:
    cls = getattr(mod, "Solution", None)
    fn = getattr(cls(), name, None) if cls else None
if fn is None:
    print(json.dumps({"error": f"no function {name!r} (or Solution.{name}) in the solution"}))
    sys.exit(0)
results = []
for i, case in enumerate(spec_cases["cases"], 1):
    args = case.get("args", [])
    kwargs = case.get("kwargs", {})
    t0 = time.perf_counter()
    try:
        got = fn(*args, **kwargs)
        ms = (time.perf_counter() - t0) * 1000
        results.append({"case": i, "passed": got == case.get("expected"),
                        "expected": case.get("expected"), "got": got, "ms": round(ms, 3)})
    except Exception as e:
        ms = (time.perf_counter() - t0) * 1000
        results.append({"case": i, "passed": False, "expected": case.get("expected"),
                        "error": f"{type(e).__name__}: {e}", "ms": round(ms, 3)})
print(json.dumps({"function": name, "results": results}, default=str))
"""


class RunTestsError(Exception):
    pass


def run_cases(solution: Path, cases: Path, timeout: float = 30.0) -> dict:
    if not solution.is_file():
        raise RunTestsError(f"no such solution file: {solution}")
    if not cases.is_file():
        raise RunTestsError(f"no such cases file: {cases}")
    try:
        json.loads(cases.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise RunTestsError(f"{cases.name} is not valid JSON: {e}") from e
    base = {"kind": "cases", "solution": solution.name, "passed": 0, "total": None, "results": []}
    t0 = time.time()
    try:
        proc = subprocess.run(
            [sys.executable, "-I", "-c", RUNNER, str(solution), str(cases)],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            cwd=str(solution.parent),
        )
    except subprocess.TimeoutExpired:
        return {**base, "timed_out": True, "timeout_seconds": timeout}
    wall = round(time.time() - t0, 3)
    try:
        last = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ""
        data = json.loads(last) if last else {}
    except json.JSONDecodeError:
        data = {}
    if "error" in data or not data:
        error = data.get("error") or (proc.stderr[-2000:] or "no output")
        return {**base, "error": error, "seconds": wall}
    results = data["results"]
    return {
        **base,
        "function": data["function"],
        "passed": sum(1 for r in results if r["passed"]),
        "total": len(results),
        "results": results,
        "seconds": wall,
    }


def run_pytest(solution: Path, tests: Path, timeout: float = 120.0) -> dict:
    if not tests.is_file():
        raise RunTestsError(f"no such test file: {tests}")
    t0 = time.time()
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(tests)],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            cwd=str(solution.parent),
        )
    except subprocess.TimeoutExpired:
        return {
            "kind": "pytest",
            "solution": solution.name,
            "timed_out": True,
            "timeout_seconds": timeout,
        }
    tail = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr[-500:]

    def count(word: str) -> int:
        m = re.search(rf"(\d+) {word}", tail)
        return int(m.group(1)) if m else 0

    passed, failed, errors = count("passed"), count("failed"), count("error")
    return {
        "kind": "pytest",
        "solution": solution.name,
        "passed": passed,
        "failed": failed + errors,
        "total": passed + failed + errors,
        "summary": tail,
        "output": proc.stdout[-4000:],
        "seconds": round(time.time() - t0, 3),
        "exit": proc.returncode,
    }


def write_result(solution: Path, result: dict) -> Path:
    out = solution.with_name(solution.stem + ".tests.json")
    out.write_text(json.dumps(result, indent=2, default=str) + "\n", encoding="utf-8")
    return out


def summary_lines(result: dict, out: Path, paths: Paths) -> list[str]:
    lines = []
    if result.get("timed_out"):
        lines.append(
            f"TIMED OUT after {result['timeout_seconds']}s: "
            "an infinite loop or a very slow solution"
        )
    elif result.get("error"):
        lines.append("could not run: " + str(result["error"]).strip().splitlines()[-1])
    elif result["kind"] == "cases":
        lines.append(
            f"{result['passed']} of {result['total']} cases passed in {result['seconds']}s "
            f"({result['function']})"
        )
        for r in result["results"]:
            if not r["passed"]:
                outcome = f"error {r['error']}" if r.get("error") else f"got {r['got']!r}"
                lines.append(f"  case {r['case']}: expected {r['expected']!r}, {outcome}")
    else:
        lines.append(f"pytest: {result['summary']}")
    try:
        rel = out.relative_to(paths.root).as_posix()
    except ValueError:
        rel = str(out)
    lines.append(f"-> {rel} (copy into the attempt's work.tests)")
    return lines
