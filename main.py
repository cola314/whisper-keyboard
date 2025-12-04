"""
Whisper 로컬 음성 인식 간단 예제
"""
import os
from pathlib import Path

import whisper


def transcribe_audio(audio_path: str, model_name: str = "base") -> str:
    """
    오디오 파일을 텍스트로 변환합니다.

    Args:
        audio_path: 오디오 파일 경로
        model_name: Whisper 모델 이름 (tiny, base, small, medium, large, turbo)

    Returns:
        인식된 텍스트
    """
    # 모델 로드 (처음 실행 시 다운로드됨)
    print(f"'{model_name}' 모델 로딩 중...")
    model = whisper.load_model(model_name)

    # 오디오 파일 인식 (절대 경로로 변환)
    audio_path = str(Path(audio_path).resolve())
    print(f"'{audio_path}' 파일 인식 중...")
    result = model.transcribe(audio_path)

    return result["text"]


def main():
    import sys

    if len(sys.argv) < 2:
        print("사용법: python main.py <오디오_파일_경로> [모델_이름]")
        print()
        print("모델 종류:")
        print("  tiny   - 가장 빠름, 정확도 낮음 (~1GB VRAM)")
        print("  base   - 빠름 (기본값)")
        print("  small  - 중간")
        print("  medium - 느림, 정확도 높음")
        print("  large  - 가장 느림, 가장 정확함 (~10GB VRAM)")
        print("  turbo  - large 수준 정확도, 빠름")
        print()
        print("예시: python main.py audio.mp3 base")
        return

    audio_path = sys.argv[1]
    model_name = sys.argv[2] if len(sys.argv) > 2 else "base"

    text = transcribe_audio(audio_path, model_name)
    print()
    print("=== 인식 결과 ===")
    print(text)


if __name__ == "__main__":
    main()
