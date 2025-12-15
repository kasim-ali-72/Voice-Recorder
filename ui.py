import tkinter as tk

class VoiceRecorderUI:
    def __init__(self, root, callbacks):
        self.root = root
        self.callbacks = callbacks

        root.title("Voice Recorder")
        root.geometry("360x640")
        root.configure(bg="white")

        tk.Label(root, text="Voice Recorder",
                 font=("Arial", 18, "bold"),
                 bg="white").pack(pady=20)

        self.canvas = tk.Canvas(root, width=220, height=220,
                                bg="white", highlightthickness=0)
        self.canvas.pack()

        self.canvas.create_oval(10, 10, 210, 210, fill="#DFF5EA", outline="")
        self.canvas.create_oval(40, 40, 180, 180, fill="#FF5A5A", outline="")
        self.canvas.create_text(110, 110, text="🎤", font=("Arial", 40))

        self.canvas.bind("<Button-1>", lambda e: callbacks["start"]())

        self.timer = tk.Label(root, text="00:00:00",
                              font=("Arial", 14), bg="white")
        self.timer.pack(pady=10)

        self.pause_btn = tk.Button(root, text="⏸",
                                   font=("Arial", 18),
                                   bg="#6ED4A7", fg="white",
                                   command=callbacks["pause"])
        self.pause_btn.pack(pady=20)

        self.stop_btn = tk.Button(root, text="Stop Recording",
                                  bg="#FF5A5A", fg="white",
                                  width=20, height=2,
                                  command=callbacks["stop"])
        self.stop_btn.pack()
