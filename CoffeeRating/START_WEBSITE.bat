@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (set PY=python) else (set PY=py)
%PY% -m pip install -r requirements.txt
if errorlevel 1 (pause & exit /b 1)
start "" http://127.0.0.1:5000
%PY% app.py
pause
