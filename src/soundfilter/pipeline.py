from soundfilter.audio_io import load_audio, save_audio
from soundfilter.filters import highpass, spectral_gate


def process_file(in_path, out_path, use_highpass=True, cutoff=80, threshold=3):
    audio, sr = load_audio(in_path)
    if use_highpass:
        audio = highpass(audio, sr, cutoff=cutoff)
    cleaned = spectral_gate(audio, sr, threshold=threshold)
    save_audio(out_path, cleaned, sr)
    return out_path


if __name__ == "__main__":
    import sys

    in_path = sys.argv[1] if len(sys.argv) > 1 else "samples/noisy.wav"
    out_path = sys.argv[2] if len(sys.argv) > 2 else "samples/pipeline_out.wav"
    print("saved", process_file(in_path, out_path))