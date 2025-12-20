# Whisper Keyboard

Whisper 로컬 음성 인식 프로젝트

## 기능

- **gui_app.py**: 데스크톱 앱 (추천)
  - Ctrl+Alt+H 글로벌 단축키로 녹음 시작/종료
  - 음성을 텍스트로 변환 후 자동 입력
  - 한글/영문 모두 지원
  - 백그라운드에서 동작
- **mic.py**: 마이크 음성 인식 (Push-to-Talk)
  - Enter 누르면 녹음 시작
  - 다시 Enter 누르면 인식 시작
- **transcribe_file.py**: 오디오 파일 음성 인식

## 설치 (Windows)

### 1. 의존성 설치

```bash
sync.bat
```

⚠️ **중요**: CUDA 의존성 유지

`sync.bat`은 `uv sync --no-install-workspace`를 실행하여 CUDA 버전의 PyTorch가 CPU 버전으로 교체되는 것을 방지합니다.

### 2. CUDA PyTorch 설치

```bash
install_cuda.bat
```

이 스크립트는 CUDA 11.8 버전의 PyTorch를 설치하고 CUDA 사용 가능 여부를 확인합니다.

## 사용법

### 데스크톱 앱 (추천)

```bash
run.bat
```

또는

```bash
python gui_app.py
```

**사용 방법:**
1. 앱 실행 후 메모장 등 다른 앱에 포커스
2. `Ctrl+Alt+H` 눌러서 녹음 시작
3. 음성으로 말하기
4. 다시 `Ctrl+Alt+H` 눌러서 녹음 종료
5. 변환된 텍스트가 자동으로 입력됨

### 마이크 음성 인식 (CLI)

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
