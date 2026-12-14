import numpy as np #This is for testing, does not affect the actual noise filter
import matplotlib.pyplot as plt

from soundfilter.audio_io import load_audio

audio, sr = load_audio("samples/noisy.wav")
time = np.arange(len(audio)) / sr

plt.figure(figsize=(10, 4))
plt.plot(time, audio)
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Waveform of noisy.wav")
plt.show()