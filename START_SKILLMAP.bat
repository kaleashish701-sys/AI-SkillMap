@echo off
title SkillMap AI
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher not found. Install Python 3.10+ and tick Add Python to PATH.
  pause
  exit /b 1
)
echo Installing required packages if needed...
py -m pip install -r requirements.txt
if errorlevel 1 (
  echo Package installation failed. Check internet connection and try again.
  pause
  exit /b 1
)
echo Starting SkillMap AI...
py -m streamlit run app.py
pause
