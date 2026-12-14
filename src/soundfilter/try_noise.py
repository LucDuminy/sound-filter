import numpy as np #This is for testing, does not affect the actual noise filter
import matplotlib.pyplot as plt

from soundfilter.audio_io import load_audio
from soundfilter.filters import stft_roundtrip, estimate_noise

audio, sr = load_audio("samples/noisy.wav")
Z, _ = stft_roundtrip(audio, sr)

noise = estimate_noise(Z)
overall = np.abs(Z).mean(axis=1)
freqs = np.fft.rfftfreq(2048, 1 / sr)

plt.figure(figsize=(10, 4))
plt.plot(freqs, 20 * np.log10(overall + 1e-12), label="average of all windows")
plt.plot(freqs, 20 * np.log10(noise + 1e-12), label="noise estimate (quietest 10%)")
plt.xlim(0, 8000)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Level (dB)")
plt.title("Noise profile")
plt.legend()
plt.show()