@echo off
title NeuraChat Backend
echo ================================================
echo   NeuraChat - FastAPI Backend
echo   http://localhost:8000
echo   API docs: http://localhost:8000/docs
echo ================================================
cd /d %~dp0
python -m uvicorn backend.main:app --reload --port 8000
pause
