@echo off
REM Whisper Keyboard 앱 실행 스크립트

echo ========================================
echo Whisper Keyboard 시작
echo ========================================
echo.

REM 가상환경 확인
if not exist ".venv\Scripts\python.exe" (
    echo 오류: 가상환경이 없습니다.
    echo.
    echo 1. sync.bat 실행
    echo 2. install_cuda.bat 실행
    echo.
    pause
    exit /b 1
)

REM 앱 실행
.venv\Scripts\python.exe gui_app.py

pause
