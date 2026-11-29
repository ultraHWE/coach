"""The app starts as a separate process the way the launcher starts it, serves on this PC only,
reports its URL on the first line, and is gone a few seconds after the page says goodbye."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request

import pytest

from coachkit.app import PING_ID


class RunningApp:
    def __init__(self, workspace, port: int = 0) -> None:
        self.stderr_file = workspace.root / "stderr.txt"
        env = {**os.environ, "COACH_WORKSPACE": str(workspace.root), "PYTHONUNBUFFERED": "1"}
        args = ["--no-browser", "--port", str(port), "--idle-timeout", "2", "--startup-grace", "20"]
        with self.stderr_file.open("w", encoding="utf-8") as stderr:
            self.process = subprocess.Popen(
                [sys.executable, "-m", "coachkit.cli", "app", *args],
                stdout=subprocess.PIPE,
                stderr=stderr,
                text=True,
                env=env,
                cwd=workspace.root,
            )
        first_line = self.process.stdout.readline().strip()
        assert first_line.startswith("URL: http://127.0.0.1:"), self.diagnostics(first_line)
        self.url = first_line.split(" ", 1)[1]

    def diagnostics(self, extra: str = "") -> str:
        if self.process.poll() is None:
            self.process.kill()
            self.process.wait()
        return f"{extra}\n--- stderr ---\n{self.stderr_file.read_text(encoding='utf-8')}"

    def get(self, path: str) -> dict:
        with urllib.request.urlopen(self.url + path, timeout=5) as reply:
            return json.load(reply)

    def post(self, path: str) -> dict:
        request = urllib.request.Request(self.url + path, method="POST")
        with urllib.request.urlopen(request, timeout=5) as reply:
            return json.load(reply)

    def wait_until_serving(self) -> None:
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            try:
                assert self.get("api/ping")["id"] == PING_ID
                return
            except OSError:
                time.sleep(0.2)
        pytest.fail(self.diagnostics("the app never answered on its port"))

    def wait_until_gone(self, seconds: float) -> int:
        try:
            return self.process.wait(timeout=seconds)
        except subprocess.TimeoutExpired:
            pytest.fail(self.diagnostics(f"still running {seconds}s after goodbye"))

    def kill_if_alive(self) -> None:
        if self.process.poll() is None:
            self.process.kill()
            self.process.wait()


def test_starts_serves_locally_and_stops_after_goodbye(workspace):
    app = RunningApp(workspace)
    try:
        app.wait_until_serving()
        assert app.url.startswith("http://127.0.0.1:")
        html = urllib.request.urlopen(app.url, timeout=5).read().decode("utf-8")
        assert "Coach" in html and "Quit" in html
        assert app.post("api/heartbeat") == {"ok": True}
        assert app.post("api/goodbye") == {"ok": True}
        assert app.wait_until_gone(10) == 0
        assert (workspace.logs / "app.log").is_file()
    finally:
        app.kill_if_alive()


def test_quit_stops_it_at_once(workspace):
    app = RunningApp(workspace)
    try:
        app.wait_until_serving()
        assert app.post("api/quit")["stopping"] is True
        assert app.wait_until_gone(10) == 0
    finally:
        app.kill_if_alive()


def test_a_second_copy_finds_the_first_and_exits(workspace):
    first = RunningApp(workspace)
    try:
        first.wait_until_serving()
        port = int(first.url.rsplit(":", 1)[1].rstrip("/"))
        second = RunningApp(workspace, port=port)
        assert second.wait_until_gone(10) == 0  # printed the first one's URL and left
        assert second.url == first.url
        assert first.process.poll() is None  # the first is still serving
        first.post("api/quit")
        first.wait_until_gone(10)
    finally:
        first.kill_if_alive()
