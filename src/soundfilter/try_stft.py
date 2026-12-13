import numpy as np

from audio_io import load_audio
from filters import stft_roundtrip

audio, sr = load_audio("samples/noisy.wav")
Z, rebuilt = stft_roundtrip(audio, sr)

print("grid shape (frequency bins, windows):", Z.shape)
print("lengths:", len(audio), len(rebuilt))
print("biggest difference:", np.max(np.abs(audio - rebuilt)))