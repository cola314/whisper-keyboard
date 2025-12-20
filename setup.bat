@echo off
chcp 65001 > nul
echo ============================================
echo   Whisper Keyboard 초기 설정
echo ============================================
echo.

REM Python 버전 확인
echo [1/3] Python 버전 확인 중...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python이 설치되어 있지 않습니다!
    echo    https://www.python.org/downloads/ 에서 Python 3.11 이상을 설치하세요.
    pause
    exit /b 1
)
echo.

REM uv 설치 확인
echo [2/3] uv 설치 확인 중...
where uv > nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  uv가 설치되어 있지 않습니다.
    echo    PowerShell에서 다음 명령어를 실행하세요:
    echo    irm https://astral.sh/uv/install.ps1 ^| iex
    pause
    exit /b 1
)
echo.

REM 의존성 설치
echo [3/3] 의존성 설치 중... (시간이 걸릴 수 있습니다)
echo.
call sync.bat
echo.

REM CUDA PyTorch 설치
echo ============================================
echo   CUDA PyTorch 설치
echo ============================================
echo.
call install_cuda.bat
echo.

echo ============================================
echo   설치 완료!
echo ============================================
echo.
echo 이제 다음 파일을 실행하세요:
echo   - run.bat (로컬 모드, CUDA GPU 필요)
echo   - run_cloud.bat (클라우드 모드, OpenAI API 키 필요)
echo.
pause
