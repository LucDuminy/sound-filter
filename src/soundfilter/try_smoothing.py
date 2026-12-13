from audio_io import load_audio, save_audio
from filters import spectral_gate

audio, sr = load_audio("samples/noisy.wav")

settings = [(3, 5), (1, 9), (5, 3)]

for freq_bins, time_frames in settings:
    cleaned = spectral_gate(audio, sr, threshold=3,
                            freq_bins=freq_bins, time_frames=time_frames)
    out_path = f"samples/gated_f{freq_bins}_t{time_frames}.wav"
    save_audio(out_path, cleaned, sr)
    print("saved", out_path)