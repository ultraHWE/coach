@echo off
rem Windows launcher. Double-click to open the Coach app (macOS and Linux: start-coach.sh).
rem It uses the virtual environment in .venv; see README.md "Setup" if it is missing.
setlocal
title Coach
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo The virtual environment is not set up yet. From this folder run:
    echo     python -m venv .venv
    echo     .venv\Scripts\pip install -e ".[dev,app]"
    echo then double-click this file again.
    pause
    exit /b 1
)

echo Starting the Coach app. Close the browser tab, or press Quit, to stop it.
".venv\Scripts\python.exe" -m coachkit.cli app
if errorlevel 1 (
    echo.
    echo The app stopped with an error. See logs\app.log
    pause
    exit /b 1
)
endlocal
