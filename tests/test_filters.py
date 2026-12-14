import numpy as np

from soundfilter.filters import highpass, spectral_gate

SR = 48000


def rms(x):
    return np.sqrt(np.mean(x ** 2))


def make_test_signal():
    rng = np.random.default_rng(0)
    noise = 0.05 * rng.standard_normal(3 * SR)
    t = np.arange(SR) / SR
    tone = np.zeros(3 * SR)
    tone[SR:2 * SR] = 0.5 * np.sin(2 * np.pi * 440 * t)
    return tone + noise


def test_highpass_removes_low_tone():
    t = np.arange(SR) / SR
    low = np.sin(2 * np.pi * 20 * t)
    assert rms(highpass(low, SR)) < 0.05 * rms(low)


def test_highpass_keeps_high_tone():
    t = np.arange(SR) / SR
    high = np.sin(2 * np.pi * 440 * t)
    assert rms(highpass(high, SR)) > 0.95 * rms(high)
    
    
def test_gate_reduces_noise():
    x = make_test_signal()
    y = spectral_gate(x, SR)
    quiet = slice(0, SR // 2)
    assert rms(y[quiet]) < 0.3 * rms(x[quiet])


def test_gate_keeps_tone():
    x = make_test_signal()
    y = spectral_gate(x, SR)
    middle = slice(int(1.2 * SR), int(1.8 * SR))
    assert rms(y[middle]) > 0.9 * rms(x[middle])


def test_gate_keeps_length():
    x = make_test_signal()
    assert len(spectral_gate(x, SR)) == len(x)