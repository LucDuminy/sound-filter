import numpy as np

from scipy import signal


def highpass(samples, sample_rate, cutoff=80, order=4):
    sos = signal.butter(order, cutoff, btype="highpass", fs=sample_rate, output="sos")
    return signal.sosfiltfilt(sos, samples)


def stft_roundtrip(samples, sample_rate, n_fft=2048, hop=512):
    _, _, Z = signal.stft(samples, fs=sample_rate, nperseg=n_fft, noverlap=n_fft - hop)
    _, rebuilt = signal.istft(Z, fs=sample_rate, nperseg=n_fft, noverlap=n_fft - hop)
    return Z, rebuilt[:len(samples)]


def estimate_noise(Z, quiet_percentile=10):
    mag = np.abs(Z)
    frame_level = mag.mean(axis=0)
    cutoff = np.percentile(frame_level, quiet_percentile)
    quiet = frame_level <= cutoff
    return mag[:, quiet].mean(axis=1)


def make_mask(Z, noise, threshold=1.5):
    mag = np.abs(Z)
    return (mag > threshold * noise[:, None]).astype(float)


def apply_mask(Z, mask, floor_db=-20):
    floor = 10 ** (floor_db / 20)
    gain = floor + (1 - floor) * mask
    return Z * gain


def spectral_gate(samples, sample_rate, n_fft=2048, hop=512, threshold=3, floor_db=-20,
                                    freq_bins=1, time_frames=9):
    noverlap = n_fft - hop
    _, _, Z = signal.stft(samples, fs=sample_rate, nperseg=n_fft, noverlap=noverlap)
    noise = estimate_noise(Z)
    mask = make_mask(Z, noise, threshold)
    mask = smooth_mask(mask, freq_bins, time_frames)
    Z_clean = apply_mask(Z, mask, floor_db)
    _, out = signal.istft(Z_clean, fs=sample_rate, nperseg=n_fft, noverlap=noverlap)
    return out[:len(samples)]


def smooth_mask(mask, freq_bins=3, time_frames=5):
    kernel = np.ones((freq_bins, time_frames)) / (freq_bins * time_frames)
    return signal.convolve2d(mask, kernel, mode="same", boundary="symm")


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
    
    