from soundfilter.audio_io import load_audio, save_audio
from soundfilter.filters import highpass, spectral_gate
from soundfilter.rnnoise_backend import denoise_rnnoise

def process_file(
    in_path, out_path, method="gate", use_highpass=True, cutoff=80, threshold=3
):
    if method == "rnnoise":
        return denoise_rnnoise(in_path, out_path)

    audio, sr = load_audio(in_path)
    if use_highpass:
        audio = highpass(audio, sr, cutoff=cutoff)
    cleaned = spectral_gate(audio, sr, threshold=threshold)
    save_audio(out_path, cleaned, sr)
    return out_path
