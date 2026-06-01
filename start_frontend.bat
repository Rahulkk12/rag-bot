@echo off
title NeuraChat Frontend
echo ================================================
echo   NeuraChat - React Frontend
echo   http://localhost:5173
echo ================================================
cd /d %~dp0\frontend
npm run dev
pause
