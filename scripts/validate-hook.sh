#!/bin/sh
# Claude Code PostToolUse hook: validate the record just written, with whichever venv exists.
# Windows (Git Bash) uses .venv/Scripts/python.exe; macOS and Linux use .venv/bin/python.
cd "$(dirname "$0")/.." || exit 0
if [ -x .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python.exe
elif [ -x .venv/bin/python ]; then PY=.venv/bin/python
else exit 0; fi
exec "$PY" -m coachkit.cli validate --from-hook
