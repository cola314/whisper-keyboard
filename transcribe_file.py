"""
한글 파일명 문제를 우회하여 m4a 파일 인식
CUDA 성능 테스트 포함
"""
from pathlib import Path
import whisper
import torch
import time


def main():
    # m4a 파일 찾기
    files = sorted(Path('.').glob('*.m4a'))

    if len(files) < 2:
        print("두 번째 파일이 없습니다.")
        return

    # 두 번째 파일 (녹음2.m4a)
    audio_file = files[1]
    print(f"파일: {audio_file}")

    # CUDA 사용 가능 여부 확인
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\n사용 디바이스: {device}")

    if device == "cuda":
        print(f"GPU: {torch.cuda.get_device_name(0)}")
        print(f"CUDA 버전: {torch.version.cuda}")

    # 모델 로드 (small 모델 - 더 정확함)
    print("\n모델 로딩 중...")
    start_load = time.time()
    model = whisper.load_model("small", device=device)
    load_time = time.time() - start_load
    print(f"모델 로드 시간: {load_time:.2f}초")

    # 인식
    print("\n인식 시작...")
    start_transcribe = time.time()
    result = model.transcribe(str(audio_file.resolve()))
    transcribe_time = time.time() - start_transcribe
    print(f"인식 완료! 소요 시간: {transcribe_time:.2f}초")

    # 결과를 파일로 저장
    with open("result.txt", "w", encoding="utf-8") as f:
        f.write(result["text"])

    print(f"\n결과:\n{result['text']}")
    print(f"\n결과가 result.txt에 저장되었습니다.")
    print(f"\n총 소요 시간: {load_time + transcribe_time:.2f}초")


if __name__ == "__main__":
    main()
