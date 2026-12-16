import numpy as np #This is for testing, does not affect the actual noise filter
import matplotlib.pyplot as plt

from soundfilter.audio_io import load_audio
from soundfilter.filters import stft_roundtrip, estimate_noise, make_mask

THRESHOLD = 3

audio, sr = load_audio("samples/noisy2_clean.wav")
Z, _ = stft_roundtrip(audio, sr)
noise = estimate_noise(Z)
mask = make_mask(Z, noise, THRESHOLD)

print("fraction of cells kept:", mask.mean())

duration = len(audio) / sr
plt.figure(figsize=(10, 4))
plt.imshow(mask, origin="lower", aspect="auto",
           extent=[0, duration, 0, sr / 2], cmap="gray")
plt.ylim(0, 8000)
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.title(f"Mask (white = keep), threshold {THRESHOLD}")
plt.show()