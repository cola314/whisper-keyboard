@echo off
chcp 65001 > nul
echo CUDA 11.8 버전 PyTorch 설치 중...
.venv\Scripts\pip.exe install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
echo.
echo CUDA 사용 가능 여부 확인 중...
.venv\Scripts\python.exe -c "import torch; print(f'CUDA 사용 가능: {torch.cuda.is_available()}'); print(f'CUDA 버전: {torch.version.cuda if torch.cuda.is_available() else \"N/A\"}'); print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"N/A\"}')"
