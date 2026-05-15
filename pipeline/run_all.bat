@echo off

cd /d "%~dp0"

echo Starting Backend...
start "" cmd /k start_backend.bat

timeout /t 5 >nul

echo Starting Frontend...
start "" cmd /k start_frontend.bat