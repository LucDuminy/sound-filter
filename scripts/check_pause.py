import numpy as np

from soundfilter.audio_io import load_audio
from soundfilter.filters import highpass, spectral_gate

def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


before, sr = load_audio("samples/noisy2.wav")
after, _ = load_audio("samples/noisy2_clean.wav")

pause = slice(int(4.1 * sr), int(4.5 * sr))
print("pause level before:", round(rms_db(before[pause]), 1), "dB")
print("pause level after: ", round(rms_db(after[pause]), 1), "dB")

filtered = highpass(before, sr)
for floor_db in [-20, -30, -40]:
    cleaned = spectral_gate(filtered, sr, floor_db=floor_db)
    print(floor_db, "dB floor ->", round(rms_db(cleaned[pause]), 1), "dB")