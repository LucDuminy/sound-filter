import numpy as np
import soundfile as sf

from soundfilter.pipeline import process_file

SR = 48000


def test_process_file_writes_output(tmp_path):
    rng = np.random.default_rng(0)
    x = (0.05 * rng.standard_normal(2 * SR)).astype("float32")
    in_path = tmp_path / "in.wav"
    out_path = tmp_path / "out.wav"
    sf.write(in_path, x, SR)

    process_file(str(in_path), str(out_path))

    y, sr = sf.read(out_path)
    assert sr == SR
    assert len(y) == len(x)