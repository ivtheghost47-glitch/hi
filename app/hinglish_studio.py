import os
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

try:
    from faster_whisper import WhisperModel
except Exception:
    WhisperModel = None

APP_NAME = "Hinglish Studio"

def romanize(text):
    # Converts Hindi Devanagari to Roman script. English words remain unchanged.
    try:
        from indic_transliteration import sanscript
        from indic_transliteration.sanscript import transliterate
        out = []
        for ch in text:
            if '\u0900' <= ch <= '\u097f':
                out.append(transliterate(ch, sanscript.DEVANAGARI, sanscript.ITRANS))
            else:
                out.append(ch)
        s = ''.join(out)
        # Make common ITRANS spellings easier to read as casual Roman Hindi.
        replacements = [
            ("RRi", "ri"), ("R^i", "ri"), ("~N", "n"), ("JN", "gy"),
            ("shh", "sh"), ("Sh", "sh"), ("Ch", "ch"), ("A", "aa"),
            ("I", "ee"), ("U", "oo"), ("R^", "r"),
        ]
        for a, b in replacements:
            s = s.replace(a, b)
        return s
    except Exception:
        return text

def ts(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

class App:
    def __init__(self, root):
        self.root = root
        root.title(APP_NAME)
        root.geometry("540x390")
        root.minsize(500, 360)
        self.audio = tk.StringVar()
        self.model = tk.StringVar(value="base")
        self.language = tk.StringVar(value="Hindi")
        self.status = tk.StringVar(value="Choose an audio or video file to begin.")
        self.make_ui()

    def make_ui(self):
        pad = {"padx": 16, "pady": 7}
        ttk.Label(self.root, text="Hinglish Studio", font=("Segoe UI", 19, "bold")).pack(anchor="w", **pad)
        ttk.Label(self.root, text="Offline Hindi / Hinglish subtitle generator").pack(anchor="w", padx=18)
        row = ttk.Frame(self.root); row.pack(fill="x", **pad)
        ttk.Entry(row, textvariable=self.audio).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Browse", command=self.browse).pack(side="left", padx=(8,0))
        opts = ttk.Frame(self.root); opts.pack(fill="x", **pad)
        ttk.Label(opts, text="Model").pack(side="left")
        ttk.Combobox(opts, textvariable=self.model, values=["tiny", "base", "small"], width=9, state="readonly").pack(side="left", padx=8)
        ttk.Label(opts, text="Output").pack(side="left", padx=(20,5))
        ttk.Combobox(opts, textvariable=self.language, values=["Hindi", "Roman Hinglish"], width=16, state="readonly").pack(side="left")
        ttk.Label(self.root, text="Tip: Base is a good starting point for a Ryzen 5 3400G. Small may be more accurate but slower.", wraplength=500).pack(anchor="w", padx=18, pady=3)
        self.go = ttk.Button(self.root, text="Generate subtitles (.srt)", command=self.start)
        self.go.pack(anchor="w", padx=18, pady=12)
        ttk.Separator(self.root).pack(fill="x", padx=16, pady=5)
        ttk.Label(self.root, textvariable=self.status, wraplength=500).pack(anchor="w", padx=18, pady=8)
        ttk.Label(self.root, text="First run downloads the selected Whisper model. After that, transcription works offline.", foreground="#666").pack(anchor="w", padx=18, pady=4)

    def browse(self):
        p = filedialog.askopenfilename(filetypes=[("Audio / Video", "*.mp3 *.wav *.m4a *.aac *.flac *.mp4 *.mkv *.mov *.webm"), ("All files", "*.*")])
        if p: self.audio.set(p)

    def start(self):
        p = self.audio.get().strip()
        if not p or not Path(p).is_file():
            messagebox.showerror(APP_NAME, "Choose a valid audio or video file first.")
            return
        if WhisperModel is None:
            messagebox.showerror(APP_NAME, "Dependencies are missing. Run INSTALL_AND_BUILD.bat.")
            return
        self.go.config(state="disabled")
        threading.Thread(target=self.transcribe, args=(p,), daemon=True).start()

    def transcribe(self, path):
        try:
            self.root.after(0, lambda: self.status.set("Loading Whisper model… first run may take a while."))
            model = WhisperModel(self.model.get(), device="cpu", compute_type="int8")
            self.root.after(0, lambda: self.status.set("Transcribing…"))
            segments, info = model.transcribe(path, language="hi", beam_size=5, vad_filter=True)
            lines = []
            for i, seg in enumerate(segments, 1):
                txt = seg.text.strip()
                if self.language.get() == "Roman Hinglish":
                    txt = romanize(txt)
                lines.extend([str(i), f"{ts(seg.start)} --> {ts(seg.end)}", txt, ""])
            out = str(Path(path).with_suffix("")) + "_hinglish.srt"
            Path(out).write_text("\n".join(lines), encoding="utf-8-sig")
            self.root.after(0, lambda: self.status.set(f"Done! Saved: {out}"))
            self.root.after(0, lambda: messagebox.showinfo(APP_NAME, f"Subtitles saved:\n{out}"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror(APP_NAME, str(e)))
            self.root.after(0, lambda: self.status.set("Something went wrong."))
        finally:
            self.root.after(0, lambda: self.go.config(state="normal"))

if __name__ == "__main__":
    root = tk.Tk()
    try:
        ttk.Style().theme_use("vista")
    except Exception:
        pass
    App(root)
    root.mainloop()
