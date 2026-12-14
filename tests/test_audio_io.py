import numpy as np #This is for testing, does not affect the actual noise filter
import soundfile as sf

from soundfilter.audio_io import load_audio

SR = 48000


def test_load_audio_stereo_becomes_mono(tmp_path):
    left = np.full(SR, 0.2, dtype="float32")
    right = np.full(SR, 0.4, dtype="float32")
    path = tmp_path / "stereo.wav"
    sf.write(path, np.column_stack([left, right]), SR)

    audio, sr = load_audio(str(path))

    assert audio.ndim == 1
    assert len(audio) == SR
    assert np.allclose(audio, 0.3, atol=1e-3)