import matplotlib.pyplot as plt
import numpy as np

from soundfilter.audio_io import load_audio

files = [
    ("samples/noisy2.wav", "Original"),
    ("samples/noisy2_clean.wav", "Spectral gate"),
    ("samples/noisy2_rnnoise.wav", "RNNoise"),
]

frame_ms = 20

plt.figure(figsize=(12, 4))
for path, label in files:
    audio, sr = load_audio(path)
    n = int(sr * frame_ms / 1000)
    frames = len(audio) // n
    chunks = audio[: frames * n].reshape(frames, n)
    level_db = 20 * np.log10(np.sqrt(np.mean(chunks ** 2, axis=1)) + 1e-6)
    time = np.arange(frames) * frame_ms / 1000
    plt.plot(time, level_db, label=label, linewidth=1)

plt.xlabel("Time (s)")
plt.ylabel("Level (dB)")
plt.title("Loudness over time (20 ms frames)")
plt.legend()
plt.ylim(-120, 0)
plt.show()