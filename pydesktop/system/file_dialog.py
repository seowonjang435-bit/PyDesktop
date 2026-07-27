import tkinter as tk
from pathlib import Path
from tkinter import filedialog


def open_file() -> Path | None:
    root = tk.Tk()
    root.withdraw()
    value = filedialog.askopenfilename()
    root.destroy()
    return Path(value) if value else None


def open_folder() -> Path | None:
    root = tk.Tk()
    root.withdraw()
    value = filedialog.askdirectory()
    root.destroy()
    return Path(value) if value else None
