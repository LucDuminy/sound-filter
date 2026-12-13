from audio_io import load_audio, save_audio
from filters import highpass

audio, sr = load_audio("samples/noisy.wav")
cleaned = highpass(audio, sr, cutoff=80)
save_audio("samples/highpassed.wav", cleaned, sr)
print("saved highpassed.wav")