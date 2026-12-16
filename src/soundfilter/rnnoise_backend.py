from soundfilter.audio_io import load_audio

def denoise_rnnoise(in_path, out_path):
    from pyrnnoise import RNNoise

    _, sr = load_audio(in_path)
    denoiser = RNNoise(sample_rate=sr)
    for _ in denoiser.denoise_wav(str(in_path), str(out_path)):
        pass
    return out_path
