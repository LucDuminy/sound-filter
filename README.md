# Sound Filter
![tests](https://github.com/LucDuminy/sound-filter/actions/workflows/tests.yml/badge.svg)
A desktop app that removes background noise from speech recordings, with two methods: classical STFT spectral gating, and RNNoise (a recurrent neural network).

![Before and after spectrograms](docs/spectrogram_before_after.png)

*Left: a recording with a washing machine running. Right: the same recording after cleaning. Both panels use the same colour scale.*

## How it works

1. **High-pass filter:** a 4th-order Butterworth filter (80 Hz cutoff) to remove low-frequency rumble.
2. **STFT:** the audio is cut into 43 ms windows (2048 samples at 48 kHz, 512-sample hop) and converted to a time-frequency grid.
3. **Noise profile:** the quietest 10% of windows are averaged to estimate the noise level at each frequency.
4. **Mask:** each cell is kept if it is louder than a threshold times the noise level at its frequency.
5. **Smoothing:** the mask is averaged over about 100 ms to reduce short on/off flicker ("musical noise").
6. **Gain and rebuild:** rejected cells are turned down by 20 dB (not zeroed), then the inverse STFT rebuilds the audio.

## Results

| Recording | Spectral gate (this project) | RNNoise (via `pyrnnoise`) |
|---|---|---|
| Washing machine behind speech | Level in a speech pause fell from -33.1 dB to -46.4 dB (13.3 dB); voice sounded unchanged | Background noise nearly gone, but the voice sounded robotic with short hums inside words |
| Music behind speech | Music chopped in and out; the singers' voices remained | Music and the singers' voices were both removed |

![Original, spectral gate and RNNoise on the washing-machine recording](docs/spectrogram_comparison.png)


The gate numbers come from one 0.4 s pause on one recording. The RNNoise results are listening notes only. RNNoise was run separately with the `pyrnnoise` package and is not part of the app yet. A measured evaluation is planned (see Roadmap).

The pause measurement is a single 0.4 s window on one recording, so treat it as an early indication. A proper evaluation with known clean speech is planned (see Roadmap).

## Usage

Developed on Windows with Python 3.13
```
pip install -r requirements.txt
pip install -e . 
python src/soundfilter/app.py
pip install pyrnnoise   # optional, enables the RNNoise method
```

Open an audio file (WAV, FLAC or OGG), set the threshold, and click **Clean audio**. A higher threshold removes more noise but can cut quiet speech and blur s and t sounds in speech.

Command line:

```
python src/soundfilter/pipeline.py input.wav output.wav
```

Tests:

```
pytest
```

## Project structure

| File | Purpose |
|---|---|
| `src/soundfilter/audio_io.py` | Read and write audio files (stereo is averaged to mono) |
| `src/soundfilter/filters.py` | High-pass filter and spectral gating |
| `src/soundfilter/pipeline.py` | Runs the full chain on a file |
| `src/soundfilter/app.py` | Tkinter desktop app |
| `tests/` | Tests using synthetic signals with known answers |
| `src/soundfilter/rnnoise_backend.py` | Optional RNNoise method (requires pyrnnoise) |

## Limitations

- Works on whole files, not live audio.
- Assumes the noise is steady. Music, chatter and other changing sounds are handled poorly.
- It cannot tell speech from other voices.
- RNNoise produced a robotic quality and short hums on the washing-machine recording; the cause was not determined.

## Roadmap

- [x] Compare against an ML denoiser (RNNoise)
- [ ] Measured evaluation: mix clean speech with noise at a known SNR and report the improvement in dB
- [ ] Real-time version and an embedded port