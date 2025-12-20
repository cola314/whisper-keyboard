#!/bin/bash
# CUDA PyTorch 설치 스크립트
# uv sync 시 CUDA 버전이 CPU 버전으로 교체되는 문제 방지

echo "========================================"
echo "CUDA PyTorch 설치 중..."
echo "========================================"
echo

# 가상환경 활성화 확인
if [ ! -f ".venv/Scripts/activate" ] && [ ! -f ".venv/bin/activate" ]; then
    echo "가상환경이 없습니다. uv sync 먼저 실행하세요."
    exit 1
fi

# CUDA 11.8 버전 PyTorch 설치
echo "CUDA 11.8 버전 PyTorch 설치 중..."
if [ -f ".venv/Scripts/pip.exe" ]; then
    # Windows (Git Bash)
    .venv/Scripts/pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
else
    # Linux/Mac
    .venv/bin/pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
fi

echo
echo "========================================"
echo "CUDA PyTorch 설치 완료!"
echo "========================================"
echo

# 설치 확인
echo "CUDA 사용 가능 여부 확인 중..."
if [ -f ".venv/Scripts/python.exe" ]; then
    # Windows (Git Bash)
    .venv/Scripts/python.exe -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}'); print(f'CUDA Version: {torch.version.cuda if torch.cuda.is_available() else \"N/A\"}')"
else
    # Linux/Mac
    .venv/bin/python -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}'); print(f'CUDA Version: {torch.version.cuda if torch.cuda.is_available() else \"N/A\"}')"
fi

echo
