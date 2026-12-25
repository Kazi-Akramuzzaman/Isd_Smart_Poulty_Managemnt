@echo off
title SmartPoultry
cd /d "%~dp0"
echo ========================================================
echo        Starting SmartPoultry Server...
echo ========================================================
echo.
echo Opening browser at http://127.0.0.1:8000/ ...
start "" "http://127.0.0.1:8000/"
echo.
echo Login:
echo Username: admin
echo Password: admin123
echo.
echo Server running. Press Ctrl+C in this window to stop.
echo ========================================================
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
pause
