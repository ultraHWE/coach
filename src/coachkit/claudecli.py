"""Claude Code as a program the app can call without a terminal (`claude -p`).

Two users: background research jobs (`jobs.py`) and the `claude-cli` model provider, which lets
the tutor and prober run on Claude through the user's Claude Code login instead of an API key.
This module only finds the program, says whether it is logged in, and builds the command line;
it never stores or reads a credential. Logging in is the user's one-time step
(`claude auth login`).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from .config import setting

LOGIN_HINT = "Log in once from a terminal: {exe} auth login"


class ClaudeCliError(Exception):
    """A one-line reason the claude program cannot be used."""


def _version_key(path: Path) -> tuple:
    """Sort key for .../claude-code/<version>/<build>/claude.exe: newest version last."""
    parts = re.findall(r"\d+", path.parent.parent.name)
    return tuple(int(p) for p in parts), path.stat().st_mtime


def find_claude(settings: dict | None = None) -> str | None:
    """The claude executable: `app.claude_command` in config/coach.yaml, then PATH, then the
    usual install folders, then the copy bundled with the Claude desktop app."""
    configured = str(setting(settings or {}, "app.claude_command", "") or "").strip()
    if configured:
        return configured if Path(configured).exists() or shutil.which(configured) else None
    found = shutil.which("claude")
    if found:
        return found
    home = Path.home()
    candidates = [
        home / ".local" / "bin" / "claude.exe",
        home / ".local" / "bin" / "claude",
        home / "AppData" / "Roaming" / "npm" / "claude.cmd",
        home / "AppData" / "Local" / "Programs" / "claude-code" / "claude.exe",
    ]
    for c in candidates:
        if c.exists():
            return str(c)
    bundled = sorted(bundled_copies(home), key=_version_key)
    if bundled:
        return str(bundled[-1])
    return None


def bundled_copies(home: Path) -> list[Path]:
    """Every claude.exe the Claude desktop app keeps, wherever Windows put it.

    The desktop app is a Store (MSIX) package: what it writes to AppData\\Roaming really lives
    in AppData\\Local\\Packages\\Claude_<id>\\LocalCache\\Roaming, and only processes started
    inside the package see it at the Roaming path. The Coach app is started from Explorer, so
    it must look in the package folder too."""
    local = Path(os.environ.get("LOCALAPPDATA") or home / "AppData" / "Local")
    roots = [home / "AppData" / "Roaming" / "Claude" / "claude-code"]
    roots += sorted(local.glob("Packages/Claude_*/LocalCache/Roaming/Claude/claude-code"))
    found: dict[str, Path] = {}
    for root in roots:
        for exe in root.glob("*/*/claude.exe"):
            found.setdefault(f"{exe.parent.parent.name}/{exe.parent.name}", exe)
    return list(found.values())


def child_env() -> dict:
    """The environment for a child claude process. Variables a host session sets for its own
    children are removed, so the child uses the user's own login, not this process's host."""
    env = dict(os.environ)
    if "CLAUDECODE" in env:  # started from inside a Claude Code session: its gateway is not ours
        env.pop("ANTHROPIC_BASE_URL", None)
    for key in list(env):
        if key == "CLAUDECODE" or (
            key.startswith("CLAUDE_CODE_")
            and key not in ("CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CODE_USE_BEDROCK")
        ):
            env.pop(key, None)
    return env


def auth_status(exe: str | None, timeout: float = 20) -> dict:
    """{"ok": bool, "detail": str}. Never raises."""
    if not exe:
        return {
            "ok": False,
            "detail": "Claude Code (the claude program) was not found on this PC; install it "
            "or set app.claude_command in config/coach.yaml.",
        }
    try:
        out = subprocess.run(
            [exe, "auth", "status"],
            capture_output=True,
            text=True,
            timeout=timeout,
            env=child_env(),
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, subprocess.TimeoutExpired) as e:
        return {"ok": False, "detail": f"could not run {exe}: {e}"}
    text = (out.stdout + out.stderr).strip()
    try:
        data = json.loads(out.stdout)
        logged = bool(data.get("loggedIn") or data.get("logged_in"))
    except (ValueError, AttributeError):
        low = text.lower()
        logged = out.returncode == 0 and "not logged in" not in low and "logged in" in low
    if logged:
        return {"ok": True, "detail": text.splitlines()[0] if text else "logged in"}
    return {"ok": False, "detail": LOGIN_HINT.format(exe=exe)}


def print_command(
    exe: str,
    *,
    model: str | None = None,
    system: str | None = None,
    tools: str = "",
    allowed: list[str] | None = None,
    stream: bool = False,
) -> list[str]:
    """`claude -p` for a non-interactive run. Always restricted: no settings files, file tools
    confined to the working folder, nothing that would ask for permission is run."""
    cmd = [
        exe,
        "-p",
        "--restricted",
        "--strict-mcp-config",
        "--no-session-persistence",
        "--permission-mode",
        "dontAsk",
        "--tools",
        tools,
        "--output-format",
        "stream-json" if stream else "json",
    ]
    if stream:
        cmd.append("--verbose")
    if model and model not in ("session", "default"):
        cmd += ["--model", model]
    if system:
        cmd += ["--system-prompt", system]
    if allowed:
        cmd += ["--allowedTools", *allowed]
    return cmd


def run_print(
    exe: str,
    prompt: str,
    *,
    system: str,
    model: str | None,
    cwd: Path,
    timeout: float,
) -> str:
    """One prompt in, the model's text out, with no tools at all (the tutor role)."""
    cmd = print_command(exe, model=model, system=system, tools="")
    try:
        out = subprocess.run(
            cmd,
            input=prompt,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(cwd),
            env=child_env(),
            encoding="utf-8",
            errors="replace",
        )
    except subprocess.TimeoutExpired as e:
        raise ClaudeCliError(f"claude gave no answer within {timeout:.0f}s") from e
    except OSError as e:
        raise ClaudeCliError(f"could not run {exe}: {e}") from e
    try:
        data = json.loads(out.stdout)
    except ValueError as e:
        detail = (out.stderr or out.stdout or "").strip()[:300]
        raise ClaudeCliError(f"claude returned no JSON result ({detail})") from e
    result = str(data.get("result") or "")
    if data.get("is_error"):
        if "not logged in" in result.lower():
            raise ClaudeCliError(LOGIN_HINT.format(exe=exe))
        raise ClaudeCliError(f"claude reported an error: {result[:300]}")
    return result
