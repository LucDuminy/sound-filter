from scipy import signal


def highpass(samples, sample_rate, cutoff=80, order=4):
    sos = signal.butter(order, cutoff, btype="highpass", fs=sample_rate, output="sos")
    return signal.sosfiltfilt(sos, samples)


if __name__ == "__main__":
    import numpy as np

    def rms(x):
        return np.sqrt(np.mean(x ** 2))

    sr = 48000
    t = np.arange(sr) / sr
    low = np.sin(2 * np.pi * 20 * t)
    high = np.sin(2 * np.pi * 440 * t)

    print("20 Hz  RMS before/after:", rms(low), rms(highpass(low, sr)))
    print("440 Hz RMS before/after:", rms(high), rms(highpass(high, sr)))