import os

import matplotlib.pyplot as plt

from soundfilter.audio_io import load_audio

pairs = [
    ("samples/noisy2.wav", "Original"),
    ("samples/noisy2_clean.wav", "Spectral gate"),
    ("samples/noisy2_rnnoise.wav", "RNNoise"),
]

fig, axes = plt.subplots(1, len(pairs), figsize=(16, 4), sharey=True)
for ax, (path, title) in zip(axes, pairs):
    audio, sr = load_audio(path)
    ax.specgram(audio, NFFT=2048, Fs=sr, noverlap=1536, cmap="magma", vmin=-160, vmax=-30)
    ax.set_ylim(0, 8000)
    ax.set_title(title)
    ax.set_xlabel("Time (s)")
axes[0].set_ylabel("Frequency (Hz)")
fig.tight_layout()

os.makedirs("docs", exist_ok=True)
fig.savefig("docs/spectrogram_comparison.png", dpi=120)
print("saved docs/spectrogram_comparison.png")