# Whisper Keyboard

음성을 텍스트로 변환하여 자동 입력하는 데스크톱 앱

## 설치

### 요구사항

- Python 3.11 이상
- uv 패키지 관리자

### 설치 방법

```bash
setup.bat
```

## 사용법

### 로컬 모드 (오프라인, GPU 권장)

```bash
run.bat
```

### 클라우드 모드 (OpenAI API)

1. `.env` 파일 생성
   ```
   OPENAI_API_KEY=your-api-key
   ```

2. 실행
   ```bash
   run_cloud.bat
   ```

### 조작법

1. 앱 실행
2. `Ctrl+Shift+H` - 녹음 시작
3. 음성 입력
4. `Ctrl+Shift+H` - 녹음 종료 및 자동 입력

## 트러블슈팅

**CUDA 사용 불가**
- GPU 드라이버 확인 또는 클라우드 모드 사용

**단축키 미작동**
- 앱 실행 중인지 확인
- 관리자 권한으로 실행

**API 오류**
- `.env` 파일에 올바른 API 키 입력
