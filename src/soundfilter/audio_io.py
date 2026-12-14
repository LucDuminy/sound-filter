import soundfile as sf

def load_audio(path):
    samples, sample_rate = sf.read(path)
    if samples.ndim > 1:
        samples = samples.mean(axis=1)
    return samples, sample_rate

def save_audio(path, samples, sample_rate):
    sf.write(path, samples, sample_rate)


if __name__ == "__main__":
    audio, sr = load_audio("samples/noisy.wav")
    print("duration (s):", len(audio) / sr)
    save_audio("samples/copy.wav", audio, sr)
    print("saved copy")