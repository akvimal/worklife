@echo off
REM Work Health Manager Launcher (Development mode)
REM Runs the application from source using Python

cd /d "%~dp0\.."
set PYTHONPATH=%CD%
.\venv\Scripts\python.exe src\main.py
pause
