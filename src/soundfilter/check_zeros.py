import numpy as np

from soundfilter.audio_io import load_audio

audio, sr = load_audio("samples/noisy2_rnnoise.wav")
print("length (s):", round(len(audio) / sr, 2))

silent = audio == 0
print("fraction of samples exactly zero:", round(float(silent.mean()), 3))

min_run = int(0.02 * sr)
padded = np.concatenate(([0], silent.astype(int), [0]))
edges = np.diff(padded)
starts = np.where(edges == 1)[0]
ends = np.where(edges == -1)[0]
for s, e in zip(starts, ends):
    if e - s >= min_run:
        print(f"zero run: {s / sr:.2f} s to {e / sr:.2f} s")