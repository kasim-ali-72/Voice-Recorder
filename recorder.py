import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import threading
import datetime
import os

class Recorder:
    def __init__(self, samplerate=44100, channels=1):
        self.samplerate = samplerate
        self.channels = channels
        self.recording = False
        self.paused = False
        self.frames = []
        self.stream = None

    def _callback(self, indata, frames, time, status):
        if self.recording and not self.paused:
            self.frames.append(indata.copy())

    def start(self):
        if self.recording:
            return

        self.recording = True
        self.paused = False
        self.frames = []

        self.stream = sd.InputStream(
            samplerate=self.samplerate,
            channels=self.channels,
            callback=self._callback
        )
        self.stream.start()
        print("🎙 Recording started")

    def pause(self):
        if self.recording:
            self.paused = not self.paused
            print("⏸ Paused" if self.paused else "▶ Resumed")

    def stop(self):
        if not self.recording:
            return

        self.recording = False
        self.stream.stop()
        self.stream.close()

        audio = np.concatenate(self.frames, axis=0)

        # 📂 Auto folder + filename
        os.makedirs("recordings", exist_ok=True)
        filename = datetime.datetime.now().strftime("recordings/rec_%Y%m%d_%H%M%S.wav")

        write(filename, self.samplerate, audio)
        print(f"💾 Saved: {filename}")

        self.frames = []
