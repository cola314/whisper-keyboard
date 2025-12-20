# 🎤 Whisper Keyboard

단축키 하나로 음성을 텍스트로 변환하여 자동 입력하는 데스크톱 앱

## ✨ 주요 기능

### 로컬 모드 (`gui_app.py`)
- 💻 완전 오프라인 동작 (Whisper 모델 로컬 실행)
- 🚀 CUDA GPU 사용 시 빠른 처리
- 🔒 개인정보 보호 (데이터가 외부로 전송되지 않음)
- 📦 큰 모델 파일 필요 (~1.5GB)

### 클라우드 모드 (`gui_cloud.py`)
- ☁️ OpenAI Whisper API 사용
- 💰 API 사용료 발생 (저렴함)
- 🪶 가벼움 (모델 다운로드 불필요)
- 🌐 인터넷 연결 필요

### 공통 기능
- ⌨️ `Ctrl+Shift+H` 글로벌 단축키로 녹음 시작/종료
- 🌍 한글/영문 등 다국어 지원
- 📝 변환된 텍스트 자동 입력
- 🎨 직관적인 GUI
- 🔄 백그라운드 동작

---

## 🛠️ 설치 방법

### 사전 요구사항

1. **Python 3.11 이상**
   - [Python 다운로드](https://www.python.org/downloads/)
   - 설치 시 "Add Python to PATH" 체크 필수

2. **uv (Python 패키지 관리자)**
   - PowerShell (관리자 권한)에서 실행:
   ```powershell
   irm https://astral.sh/uv/install.ps1 | iex
   ```

3. **NVIDIA GPU 드라이버** (로컬 모드 사용 시, 선택사항)
   - CUDA 11.8 호환 드라이버 설치
   - [NVIDIA 드라이버 다운로드](https://www.nvidia.com/Download/index.aspx)

### 설치 단계

#### 방법 1: 자동 설치 (추천)

```bash
setup.bat
```

위 명령어 하나로 모든 의존성이 자동 설치됩니다.

#### 방법 2: 수동 설치

1. **의존성 설치**
   ```bash
   sync.bat
   ```

2. **CUDA PyTorch 설치** (로컬 모드 사용 시)
   ```bash
   install_cuda.bat
   ```

---

## 🚀 사용 방법

### 로컬 모드 (CUDA GPU 필요)

```bash
run.bat
```

또는 더블클릭으로 `run.bat` 실행

### 클라우드 모드 (OpenAI API 키 필요)

1. **API 키 설정**
   - `.env` 파일 생성 (`.env.example` 참고)
   - 내용:
     ```
     OPENAI_API_KEY=sk-your-api-key-here
     ```
   - [OpenAI API 키 발급](https://platform.openai.com/api-keys)

2. **실행**
   ```bash
   run_cloud.bat
   ```

### 사용 방법

1. 앱 실행
2. 메모장, 브라우저 등 텍스트 입력할 곳에 포커스
3. `Ctrl+Shift+H` 눌러서 녹음 시작
4. 음성으로 말하기
5. 다시 `Ctrl+Shift+H` 눌러서 녹음 종료
6. 변환된 텍스트가 자동으로 입력됨!

---

## 📋 파일 구조

```
whisper-keyboard/
├── gui_app.py           # 로컬 모드 앱
├── gui_cloud.py         # 클라우드 모드 앱
├── run.bat              # 로컬 모드 실행
├── run_cloud.bat        # 클라우드 모드 실행
├── setup.bat            # 초기 설정 스크립트
├── sync.bat             # 의존성 설치
├── install_cuda.bat     # CUDA PyTorch 설치
├── .env.example         # 환경변수 예시
├── pyproject.toml       # 프로젝트 설정
└── README.md            # 이 파일
```

---

## 🔧 트러블슈팅

### CUDA 사용 불가

**증상:** "CUDA 사용 가능: False" 메시지

**해결방법:**
1. NVIDIA GPU 드라이버가 설치되어 있는지 확인
2. `install_cuda.bat` 다시 실행
3. GPU가 없다면 CPU 모드로 동작 (느릴 수 있음)
4. 또는 클라우드 모드 사용

### 단축키가 작동하지 않음

**증상:** `Ctrl+Shift+H`를 눌러도 녹음이 시작되지 않음

**해결방법:**
1. 앱이 실행 중인지 확인
2. 다른 프로그램이 같은 단축키를 사용하는지 확인
3. 관리자 권한으로 실행 (일부 앱에서 필요)

### 텍스트가 자동 입력되지 않음

**해결방법:**
1. 텍스트를 입력할 위치에 커서가 있는지 확인
2. 클립보드 권한 확인
3. 변환된 텍스트를 수동으로 붙여넣기 (`Ctrl+V`)

### OpenAI API 오류

**증상:** "OPENAI_API_KEY가 설정되지 않았습니다"

**해결방법:**
1. `.env` 파일이 있는지 확인
2. API 키가 올바르게 입력되었는지 확인
3. API 키에 사용 가능한 크레딧이 있는지 확인

---

## 💡 팁

- **로컬 vs 클라우드 선택**
  - GPU 있음 + 개인정보 중요 → 로컬 모드
  - GPU 없음 or 빠른 시작 원함 → 클라우드 모드

- **녹음 품질**
  - 조용한 환경에서 녹음
  - 마이크와 적당한 거리 유지
  - 명확하게 발음

- **모델 크기 조정** (로컬 모드)
  - `gui_app.py`의 `MODEL_NAME` 변경
  - `tiny`, `base`, `small`, `medium`, `large`
  - 작을수록 빠르지만 정확도 낮음

---

## 📝 라이선스

MIT License

## 🤝 기여

이슈나 PR은 언제나 환영합니다!
