import matplotlib.pyplot as plt #This is for testing, does not affect the actual noise filter

from soundfilter.audio_io import load_audio

audio, sr = load_audio("samples/noisy2.wav")

plt.figure(figsize=(10, 4))
plt.specgram(audio, NFFT=2048, Fs=sr, noverlap=1536, cmap="magma")
plt.ylim(0, 8000)
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.title("Spectrogram of noisy.wav")
plt.colorbar(label="Power (dB)")
plt.show()