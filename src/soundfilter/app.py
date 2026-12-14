import tkinter as tk
import threading
from tkinter import filedialog

from soundfilter.pipeline import process_file

selected_path = None


def choose_file():
    global selected_path
    path = filedialog.askopenfilename(filetypes=[("Audio", "*.wav *.flac *.ogg")])
    if path:
        selected_path = path
        file_label.config(text=path)
        status_label.config(text="")


def clean_file():
    if selected_path is None:
        status_label.config(text="Open a file first.")
        return
    out_path = filedialog.asksaveasfilename(
        defaultextension=".wav", filetypes=[("WAV", "*.wav")]
    )
    if not out_path:
        return
    if out_path == selected_path:
        status_label.config(text="Choose a different name for the output file.")
        return
    status_label.config(text="Cleaning...")
    clean_button.config(state="disabled")
    threshold = threshold_slider.get()
    worker = threading.Thread(
        target=run_cleaning, args=(selected_path, out_path, threshold), daemon=True
    )
    worker.start()


def run_cleaning(in_path, out_path, threshold):
    try:
        process_file(in_path, out_path, threshold=threshold)
        message = "Saved: " + out_path
    except Exception as error:
        message = "Error: " + str(error)
    root.after(0, finish_cleaning, message)


def finish_cleaning(message):
    status_label.config(text=message)
    clean_button.config(state="normal")


root = tk.Tk()
root.title("Sound Filter")
root.geometry("420x320")

open_button = tk.Button(root, text="Open audio file...", command=choose_file)
open_button.pack(pady=15)

file_label = tk.Label(root, text="No file selected", wraplength=380)
file_label.pack()


threshold_slider = tk.Scale(
    root,
    from_=1.0,
    to=6.0,
    resolution=0.5,
    orient="horizontal",
    length=300,
    label="Threshold (higher = more aggressive)",
)
threshold_slider.set(3)
threshold_slider.pack(pady=10)


clean_button = tk.Button(root, text="Clean audio", command=clean_file)
clean_button.pack(pady=15)

status_label = tk.Label(root, text="", wraplength=380)
status_label.pack()

root.mainloop()