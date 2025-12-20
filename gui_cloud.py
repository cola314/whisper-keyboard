"""
Whisper 키보드 데스크톱 앱 (클라우드 버전)
OpenAI Whisper API 사용
Ctrl+Shift+H로 음성 녹음 및 텍스트 입력
"""
import threading
import queue
import time
import tkinter as tk
from tkinter import ttk
import numpy as np
import sounddevice as sd
import keyboard
import pyautogui
import pyperclip
import os
import tempfile
import wave
from openai import OpenAI
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

# 설정
SAMPLE_RATE = 16000
HOTKEY = "ctrl+shift+h"


class WhisperKeyboardCloudApp:
    def __init__(self):
        # OpenAI 클라이언트 초기화
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY가 설정되지 않았습니다.\n"
                ".env 파일에 OPENAI_API_KEY=your-api-key 를 추가하세요."
            )
        self.client = OpenAI(api_key=api_key)

        # 상태 변수
        self.is_recording = False
        self.frames = []
        self.stream = None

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
            text="🎤 Whisper Cloud",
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

        # 글로벌 단축키 등록
        keyboard.add_hotkey(HOTKEY, self.toggle_recording)

        # 윈도우 닫기 이벤트
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        print("OpenAI Whisper API 클라우드 모드 준비 완료!")

    def toggle_recording(self):
        """녹음 시작/종료 토글"""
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
        temp_file = None
        try:
            # 오디오 데이터 준비
            audio = np.concatenate(self.frames, axis=0)

            # int16 형식으로 변환 (WAV 파일용)
            audio_int16 = (audio * 32767).astype(np.int16)

            # 임시 WAV 파일 생성
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
                temp_file = f.name

            # WAV 파일로 저장
            with wave.open(temp_file, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)  # 16-bit
                wav_file.setframerate(SAMPLE_RATE)
                wav_file.writeframes(audio_int16.tobytes())

            # OpenAI API로 변환
            print("OpenAI Whisper API 변환 중...")
            with open(temp_file, "rb") as audio_file:
                transcription = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file
                    # language 파라미터 제거 -> 자동 언어 감지 (멀티 언어 지원)
                )

            text = transcription.text.strip()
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

        finally:
            # 임시 파일 삭제
            if temp_file and os.path.exists(temp_file):
                try:
                    os.remove(temp_file)
                except:
                    pass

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
        print(f"Whisper Keyboard (Cloud) 시작!")
        print(f"단축키: {HOTKEY.upper()}")
        print(f"OpenAI API 사용")
        self.root.mainloop()


def main():
    try:
        app = WhisperKeyboardCloudApp()
        app.run()
    except ValueError as e:
        print(f"\n오류: {e}")
        print("\n사용 방법:")
        print("1. .env 파일을 생성하세요")
        print("2. .env 파일에 다음 내용을 추가하세요:")
        print("   OPENAI_API_KEY=your-api-key-here")
        print("3. 다시 실행하세요")
        input("\n아무 키나 누르면 종료...")


if __name__ == "__main__":
    main()
