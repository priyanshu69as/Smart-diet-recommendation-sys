@echo off

cd /d "%~dp0..\Backend"

start cmd /k "python -m uvicorn main:app --reload"