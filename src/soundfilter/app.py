import tkinter as tk
from tkinter import filedialog

from pipeline import process_file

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
    root.update()
    try:
        process_file(selected_path, out_path, threshold=threshold_slider.get())
        status_label.config(text="Saved: " + out_path)
    except Exception as error:
        status_label.config(text="Error: " + str(error))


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