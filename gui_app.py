"""
Whisper 키보드 데스크톱 앱
Ctrl+Shift+H로 음성 녹음 및 텍스트 입력
"""
import threading
import queue
import time
import tkinter as tk
from tkinter import ttk
import numpy as np
import sounddevice as sd
import whisper
import torch
import keyboard
import pyautogui
import pyperclip

# 설정
SAMPLE_RATE = 16000
MODEL_NAME = "medium"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
HOTKEY = "ctrl+shift+h"


class WhisperKeyboardApp:
    def __init__(self):
        # 상태 변수
        self.is_recording = False
        self.frames = []
        self.stream = None
        self.model = None

        # 스레드 통신
        self.recording_event = threading.Event()
        self.processing_queue = queue.Queue()

        # GUI 초기화
        self.root = tk.Tk()
        self.root.title("🎤 Whisper Keyboard")
        self.root.attributes('-topmost', True)  # 항상 최상위
        self.root.geometry("320x180+1600+20")  # 우상단 위치, 크기 증가
        self.root.resizable(False, False)
        self.root.configure(bg="#2C3E50")  # 다크 블루 배경

        # 메인 프레임
        main_frame = tk.Frame(self.root, bg="#2C3E50")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 타이틀
        title_label = tk.Label(
            main_frame,
            text="🎤 Whisper Local",
            font=("맑은 고딕", 16, "bold"),
            bg="#2C3E50",
            fg="#ECF0F1"
        )
        title_label.pack(pady=(0, 15))

        # 상태 프레임
        status_frame = tk.Frame(main_frame, bg="#34495E", relief="flat", bd=0)
        status_frame.pack(fill="x", pady=(0, 15))

        # 상태 레이블
        self.status_label = tk.Label(
            status_frame,
            text="⏸️ 대기 중",
            font=("맑은 고딕", 14, "bold"),
            bg="#34495E",
            fg="#ECF0F1",
            pady=12
        )
        self.status_label.pack(fill="x")

        # 단축키 안내
        self.hotkey_label = tk.Label(
            main_frame,
            text=f"단축키: {HOTKEY.upper()}",
            font=("맑은 고딕", 10),
            bg="#2C3E50",
            fg="#95A5A6"
        )
        self.hotkey_label.pack(pady=(0, 10))

        # 닫기 버튼
        self.close_button = tk.Button(
            main_frame,
            text="종료",
            command=self.on_close,
            font=("맑은 고딕", 10),
            bg="#E74C3C",
            fg="white",
            activebackground="#C0392B",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=6,
            padx=20
        )
        self.close_button.pack()

        # 모델 로드 (백그라운드에서)
        self.status_label.config(text="⏳ 모델 로딩 중...", bg="#3498DB")  # 파란색
        self.root.update()
        threading.Thread(target=self.load_model, daemon=True).start()

        # 글로벌 단축키 등록
        keyboard.add_hotkey(HOTKEY, self.toggle_recording)

        # 윈도우 닫기 이벤트
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def load_model(self):
        """Whisper 모델 로드"""
        try:
            print(f"'{MODEL_NAME}' 모델 로딩 중... (Device: {DEVICE})")
            self.model = whisper.load_model(MODEL_NAME, device=DEVICE)
            print("모델 로드 완료!")
            self.root.after(0, lambda: self.status_label.config(
                text="⏸️ 대기 중",
                bg="#34495E"  # 기본 배경색
            ))
        except Exception as e:
            print(f"모델 로드 실패: {e}")
            self.root.after(0, lambda: self.status_label.config(
                text=f"❌ 오류",
                bg="#C0392B"  # 다크 레드
            ))

    def toggle_recording(self):
        """녹음 시작/종료 토글"""
        if not self.model:
            print("모델이 아직 로드되지 않았습니다.")
            return

        if self.is_recording:
            # 녹음 종료
            self.stop_recording()
        else:
            # 녹음 시작
            self.start_recording()

    def start_recording(self):
        """녹음 시작"""
        self.is_recording = True
        self.frames = []

        print("녹음 시작...")
        self.root.after(0, lambda: self.status_label.config(
            text="🔴 녹음 중...",
            bg="#E74C3C"  # 빨간색
        ))

        # 오디오 콜백
        def audio_callback(indata, frame_count, time_info, status):
            if status:
                print(f"오디오 상태: {status}")
            self.frames.append(indata.copy())

        # 녹음 스트림 시작
        try:
            self.stream = sd.InputStream(
                samplerate=SAMPLE_RATE,
                channels=1,
                callback=audio_callback
            )
            self.stream.start()
        except Exception as e:
            print(f"녹음 시작 실패: {e}")
            self.is_recording = False
            self.root.after(0, lambda: self.status_label.config(
                text=f"❌ 오류",
                bg="#C0392B"  # 다크 레드
            ))

    def stop_recording(self):
        """녹음 종료 및 변환"""
        self.is_recording = False

        # 스트림 종료
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None

        print("녹음 종료. 변환 중...")
        self.root.after(0, lambda: self.status_label.config(
            text="⏳ 변환 중...",
            bg="#F39C12"  # 주황색
        ))

        # 녹음 데이터 처리
        if len(self.frames) == 0:
            print("녹음된 데이터가 없습니다.")
            self.root.after(0, lambda: self.status_label.config(
                text="⏸️ 대기 중",
                bg="#34495E"  # 기본 배경색
            ))
            return

        # 백그라운드에서 변환
        threading.Thread(target=self.process_audio, daemon=True).start()

    def process_audio(self):
        """음성 변환 및 키보드 입력"""
        try:
            # 오디오 데이터 준비
            audio = np.concatenate(self.frames, axis=0).flatten()
            audio_float = audio.astype(np.float32)

            # Whisper 변환
            print("Whisper 변환 중...")
            result = self.model.transcribe(audio_float)
            text = result['text'].strip()

            print(f"변환 결과: {text}")

            if text:
                # 키보드 입력 (클립보드 사용)
                print("키보드 입력 중...")
                pyperclip.copy(text)
                time.sleep(0.1)  # 클립보드 복사 안정화
                pyautogui.hotkey('ctrl', 'v')
                print("입력 완료!")
            else:
                print("변환된 텍스트가 없습니다.")

            # 상태 복원
            self.root.after(0, lambda: self.status_label.config(
                text="⏸️ 대기 중",
                bg="#34495E"  # 기본 배경색
            ))

        except Exception as e:
            print(f"변환 실패: {e}")
            self.root.after(0, lambda: self.status_label.config(
                text=f"❌ 오류",
                bg="#C0392B"  # 다크 레드
            ))

    def on_close(self):
        """앱 종료"""
        print("앱 종료 중...")

        # 녹음 중이면 종료
        if self.is_recording and self.stream:
            self.stream.stop()
            self.stream.close()

        # 단축키 해제
        try:
            keyboard.unhook_all_hotkeys()
        except:
            pass

        self.root.quit()
        self.root.destroy()

    def run(self):
        """앱 실행"""
        print(f"Whisper Keyboard 시작!")
        print(f"단축키: {HOTKEY.upper()}")
        print(f"Device: {DEVICE}")
        self.root.mainloop()


def main():
    app = WhisperKeyboardApp()
    app.run()


if __name__ == "__main__":
    main()
