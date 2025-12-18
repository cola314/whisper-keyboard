# Whisper Keyboard

Whisper 로컬 음성 인식 프로젝트

## 기능

- **mic.py**: 마이크 음성 인식 (Push-to-Talk)
  - Enter 누르면 녹음 시작
  - 다시 Enter 누르면 인식 시작
- **transcribe_file.py**: 오디오 파일 음성 인식

## 설치

### 의존성 설치

```bash
uv sync
```

⚠️ **중요**: CUDA 의존성 유지

`uv sync` 대신 `uv sync --no-install-workspace` 또는 수동으로 의존성을 관리하지 않으면 CUDA 버전의 PyTorch가 CPU 버전으로 교체될 수 있습니다. CUDA 지원을 유지하려면:

```bash
# CUDA 의존성이 날아가지 않도록 주의
# 필요한 경우 torch를 수동으로 설치
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 사용법

### 마이크 음성 인식

```bash
python mic.py
```

### 오디오 파일 인식

```bash
python transcribe_file.py <audio_file_path>
```

## 요구사항

- Python >= 3.11
- CUDA 지원 GPU (선택사항, CPU에서도 작동하나 속도가 느림)
