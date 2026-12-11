@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Python setup has not been completed.
    echo First run: python setup_dependencies.py
    pause
    exit /b 1
)
".venv\Scripts\python.exe" run_combat_sim.py
pause
