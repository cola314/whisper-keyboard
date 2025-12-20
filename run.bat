@echo off
chcp 65001 > nul
echo 🎤 Whisper Keyboard (로컬 모드) 시작 중...
echo.
.venv\Scripts\python.exe gui_app.py
pause
