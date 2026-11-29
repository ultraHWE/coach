#!/bin/sh
# macOS / Linux launcher: open the Coach app (the Windows one is 'Start Coach App.cmd').
cd "$(dirname "$0")" || exit 1
if [ ! -x .venv/bin/python ]; then
  echo "No virtual environment yet. From this folder run:"
  echo "    python3 -m venv .venv && .venv/bin/pip install -e \".[dev,app,voice,tts]\""
  exit 1
fi
exec .venv/bin/python -m coachkit.cli app
