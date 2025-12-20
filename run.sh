#!/bin/bash
# Whisper Keyboard 앱 실행 스크립트

echo "========================================"
echo "Whisper Keyboard 시작"
echo "========================================"
echo

# 가상환경 확인
if [ ! -f ".venv/Scripts/python.exe" ] && [ ! -f ".venv/bin/python" ]; then
    echo "오류: 가상환경이 없습니다."
    echo
    echo "1. sync.sh 실행"
    echo "2. install_cuda.sh 실행"
    echo
    exit 1
fi

# 앱 실행
if [ -f ".venv/Scripts/python.exe" ]; then
    # Windows (Git Bash)
    .venv/Scripts/python.exe gui_app.py
else
    # Linux/Mac
    .venv/bin/python gui_app.py
fi
