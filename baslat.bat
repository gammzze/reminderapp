@echo off
title Reminder App Baslatici
cd /d %~dp0

echo Backend baslatiliyor...
start cmd /k "venv\Scripts\python.exe -m uvicorn main:app --reload"

:: Live Server'in kendine gelmesi icin 3 saniye bekle
timeout /t 3 >nul

echo Tarayici aciliyor...
start http://127.0.0.1:5500/index.html
exit