"""
마이크 음성 인식 (Push-to-Talk)
Enter 누르면 녹음 시작, 다시 Enter 누르면 인식
"""
import numpy as np
import sounddevice as sd
import whisper
import torch

# 설정
SAMPLE_RATE = 16000
MODEL_NAME = "medium"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


def record_audio():
    """Enter 누를 때까지 녹음"""
    print("녹음 중... (Enter 누르면 종료)")

    frames = []

    def callback(indata, frame_count, time_info, status):
        frames.append(indata.copy())

    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, callback=callback):
        input()  # Enter 대기

    return np.concatenate(frames, axis=0).flatten()


def main():
    # 모델 로드
    print(f"'{MODEL_NAME}' 모델 로딩 중... (Device: {DEVICE})")
    model = whisper.load_model(MODEL_NAME, device=DEVICE)
    print("모델 로드 완료!\n")

    while True:
        print("=" * 40)
        input("Enter 누르면 녹음 시작 (Ctrl+C 종료)")

        # 녹음
        audio = record_audio()

        # 인식
        print("인식 중...")
        audio_float = audio.astype(np.float32)
        result = model.transcribe(audio_float)

        print(f"\n결과: {result['text']}\n")


if __name__ == "__main__":
    main()
