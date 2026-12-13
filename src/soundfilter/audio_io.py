import soundfile as sf

def load_audio(path): # function to load audio
    samples, sample_rate = sf.read(path)
    return samples, sample_rate

def save_audio(path, samples, sample_rate):
    sf.write(path, samples, sample_rate)


if __name__ == "__main__":
    audio, sr = load_audio("samples/noisy.wav")
    print("duration (s):", len(audio) / sr)
    save_audio("samples/copy.wav", audio, sr)
    print("saved copy")