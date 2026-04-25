@echo off
title DataMind AI - Starting...
color 0A

echo.
echo  ================================
echo   DataMind AI - Auto Launcher
echo  ================================
echo.

:: ── Start Ollama in background ────────────────────────────────────────────────
echo  [1/3] Starting Ollama AI...
tasklist /fi "imagename eq ollama.exe" 2>nul | find /i "ollama.exe" >nul
if %errorlevel% == 0 (
    echo        Ollama already running. OK.
) else (
    start /min "" "ollama" serve
    timeout /t 3 /nobreak >nul
    echo        Ollama started.
)

:: ── Pull model if not downloaded yet ─────────────────────────────────────────
echo  [2/3] Checking AI model...
ollama list | find "llama3.2:1b" >nul
if %errorlevel% == 0 (
    echo        Model llama3.2:1b found. OK.
) else (
    echo        Downloading llama3.2:1b (800MB, one time only)...
    ollama pull llama3.2:1b
)

:: ── Start FastAPI backend ─────────────────────────────────────────────────────
echo  [3/3] Starting DataMind backend...
cd /d "%~dp0backend"

if not exist "venv\Scripts\activate.bat" (
    echo        Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt --quiet
) else (
    call venv\Scripts\activate
)

echo.
echo  ================================
echo   All systems running!
echo   Open: datamind-ai.html
echo   API:  http://localhost:8000
echo  ================================
echo.
echo  (Keep this window open while using DataMind)
echo.

uvicorn main:app --reload --port 8000

pause
