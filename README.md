# Sound Filter

![tests](https://github.com/LucDuminy/sound-filter/actions/workflows/tests.yml/badge.svg)

A desktop app that removes background noise from speech recordings, with two methods: classical STFT spectral gating, and RNNoise (a recurrent neural network). It processes whole audio files; it is not a real-time tool.

![Before and after spectrograms](docs/spectrogram_before_after.png)

*Left: a recording with a washing machine running. Right: the same recording after cleaning with the spectral gate. Both panels use the same colour scale.*

## How it works

1. **High-pass filter:** a 4th-order Butterworth filter (80 Hz cutoff), applied forward and backward for zero phase distortion, removes low-frequency rumble.
2. **STFT:** the audio is cut into overlapping windows of 2048 samples (43 ms at 48 kHz) with a 512-sample hop, and converted to a time-frequency grid.
3. **Noise profile:** the quietest 10% of windows are averaged to estimate the noise level at each frequency.
4. **Mask:** each cell of the grid is kept if it is louder than a threshold times the noise level at its frequency.
5. **Smoothing:** the mask is averaged over 9 frames (about 100 ms) to reduce short on/off flicker ("musical noise").
6. **Gain and rebuild:** rejected cells are turned down by up to 20 dB (not zeroed), then the inverse STFT rebuilds the audio.

### Default parameters

| Parameter | Default | Meaning |
|---|---|---|
| High-pass cutoff | 80 Hz | Frequencies below this are removed |
| High-pass order | 4 | Steepness of the filter |
| Window size (`n_fft`) | 2048 samples | Frequency resolution vs. time resolution |
| Hop | 512 samples | Spacing between windows (75% overlap) |
| Threshold | 3 | Cell kept if louder than 3x the noise level (adjustable with the slider in the app) |
| Floor | -20 dB | Maximum attenuation of rejected cells |
| Quiet percentile | 10% | Share of windows used to estimate the noise |
| Smoothing | 1 bin x 9 frames | Frequency bins x time frames averaged in the mask |

## Results

| Recording | Spectral gate (this project) | RNNoise (via `pyrnnoise`) |
|---|---|---|
| Washing machine behind speech | Level in a speech pause fell from -33.1 dB to -46.4 dB (13.3 dB); voice sounded unchanged | Background noise nearly gone, but the voice sounded robotic with short hums inside words |
| Music behind speech | Music chopped in and out; the singers' voices remained | Music and the singers' voices were both removed |

![Original, spectral gate and RNNoise on the washing-machine recording](docs/spectrogram_comparison.png)

The gate numbers come from a single 0.4 s pause on one recording, so they are only an early indication. The RNNoise results are listening notes only. RNNoise is available in both the app and the command line when `pyrnnoise` is installed. A proper evaluation with known clean speech is planned (see Roadmap).

## Usage

Developed on Windows with Python 3.13.

```bash
pip install -r requirements.txt
pip install -e .
pip install pyrnnoise   # optional, enables the RNNoise method
python src/soundfilter/app.py
```

Open an audio file (WAV, FLAC or OGG), choose a method (**Spectral gate** or **RNNoise**), adjust the threshold if using the gate, and click **Clean audio**. A higher threshold removes more noise but can cut quiet speech and blur "s" and "t" sounds.

Command line:

```bash
python src/soundfilter/pipeline.py input.wav output.wav [gate|rnnoise]
```

Tests:

```bash
pytest
```

The tests run automatically on every push through GitHub Actions.

## Project structure

| File | Purpose |
|---|---|
| `src/soundfilter/audio_io.py` | Read and write audio files (stereo is averaged to mono) |
| `src/soundfilter/filters.py` | High-pass filter and spectral gating |
| `src/soundfilter/rnnoise_backend.py` | Optional RNNoise method (requires `pyrnnoise`) |
| `src/soundfilter/pipeline.py` | Runs the full chain on a file |
| `src/soundfilter/app.py` | Tkinter desktop app |
| `tests/` | Tests using synthetic signals with known answers |

## Limitations

- **Steady noise only.** The gate assumes the noise does not change. Music, chatter and other changing sounds are handled poorly.
- **Needs noise-only moments.** The noise profile comes from the quietest 10% of windows, so the recording needs some stretches with no speech. If speech is continuous, parts of it can be mistaken for noise and removed.
- **Cannot tell speech from other voices.**
- **Not real-time.** Whole files are processed at once.
- RNNoise produced a robotic quality and short hums on the washing-machine recording.

## Roadmap

- [x] Compare against an ML denoiser (RNNoise)
- [ ] Measured evaluation: mix clean speech with noise at a known SNR and report the improvement in dB
- [ ] Real-time input from a microphone

## License

See the [LICENSE](LICENSE) file.
