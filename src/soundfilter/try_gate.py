from audio_io import load_audio, save_audio
from filters import spectral_gate

audio, sr = load_audio("samples/noisy.wav")
cleaned = spectral_gate(audio, sr, threshold=3)
save_audio("samples/gated_smooth.wav", cleaned, sr)
print("saved gated_smooth.wav")