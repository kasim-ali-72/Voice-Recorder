import tkinter as tk
from ui import VoiceRecorderUI
from recorder import Recorder

recorder = Recorder()

root = tk.Tk()

def start():
    recorder.start()

def pause():
    recorder.pause()

def stop():
    recorder.stop()
    ui.timer.config(text="00:00:00")

ui = VoiceRecorderUI(
    root,
    callbacks={
        "start": start,
        "pause": pause,
        "stop": stop
    }
)


def timer_loop():
    sec = recorder.update_timer()
    mins = sec // 60
    secs = sec % 60
    ui.timer.config(text=f"00:{mins:02d}:{secs:02d}")
    root.after(1000,timer_loop)

timer_loop()
root.mainloop()