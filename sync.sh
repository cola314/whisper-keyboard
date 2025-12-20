#!/bin/bash
# uv sync를 --no-install-workspace 옵션으로 실행
# CUDA 의존성이 날아가지 않도록 함

echo "========================================"
echo "uv sync 실행 중 (CUDA 보존 모드)"
echo "========================================"
echo

uv sync --no-install-workspace

echo
echo "========================================"
echo "sync 완료!"
echo "========================================"
echo
echo "주의: CUDA PyTorch가 설치되지 않았다면"
echo "install_cuda.sh를 실행하세요."
echo
