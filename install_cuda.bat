@echo off
REM CUDA PyTorch 설치 스크립트
REM uv sync 시 CUDA 버전이 CPU 버전으로 교체되는 문제 방지

echo ========================================
echo CUDA PyTorch 설치 중...
echo ========================================
echo.

REM 가상환경 활성화 확인
if not exist ".venv\Scripts\activate.bat" (
    echo 가상환경이 없습니다. uv sync 먼저 실행하세요.
    pause
    exit /b 1
)

REM CUDA 11.8 버전 PyTorch 설치
echo CUDA 11.8 버전 PyTorch 설치 중...
.venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

echo.
echo ========================================
echo CUDA PyTorch 설치 완료!
echo ========================================
echo.

REM 설치 확인
echo CUDA 사용 가능 여부 확인 중...
.venv\Scripts\python.exe -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}'); print(f'CUDA Version: {torch.version.cuda if torch.cuda.is_available() else \"N/A\"}')"

echo.
pause
