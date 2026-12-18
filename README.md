# PY Audio Visualization

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![CI](https://github.com/webkolog/py-audio-visualization/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-audio-visualization/actions)
[![Latest Release](https://img.shields.io/github/v/release/webkolog/py-audio-visualization?color=blue)](https://github.com/webkolog/py-audio-visualization/releases)

**Version:** 1.0

**Created Date:** 2026-12-18

**Last Updated:** 2026-12-18

**Compatibility:** Python 3.8+

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

---

**PY Audio Visualization** is a Python script built with `librosa` and `matplotlib` that loads audio samples and renders amplitude waveform plots for quick audio inspection and visualization.

## Installation

Install the required Python packages (`librosa` and `matplotlib`) using `pip`:

```bash
pip install librosa matplotlib

```

Save or clone `py-audio-visualization.py` from the repository:

```bash
git clone https://github.com/webkolog/py-audio-visualization.git
cd py-audio-visualization

```

## Usage

### Run the Sample Waveform Script

The script loads `librosa`'s built-in `'trumpet'` sample audio, plots its time-domain waveform on a `10x4` inch figure, and opens the `matplotlib` plot window:

```python
import librosa
import librosa.display
import matplotlib.pyplot as plt

y, sr = librosa.load(librosa.example('trumpet'))
plt.figure(figsize=(10, 4))
librosa.display.waveshow(y, sr=sr)
plt.title("Waveform of Sample Audio")
plt.show()

```

### Visualize a Custom Audio File

Pass a local audio file path (such as `.wav`, `.mp3`, or `.flac`) to `librosa.load()` instead of `librosa.example('trumpet')`:

```python
import librosa
import librosa.display
import matplotlib.pyplot as plt

audio_path = "path/to/your/audio.wav"
y, sr = librosa.load(audio_path, sr=None)

plt.figure(figsize=(10, 4))
librosa.display.waveshow(y, sr=sr)
plt.title(f"Waveform: {audio_path}")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.tight_layout()
plt.show()

```

### Save Waveform to an Image File

Use `plt.savefig()` before `plt.show()` to export the waveform directly as a PNG or SVG image:

```python
import librosa
import librosa.display
import matplotlib.pyplot as plt

y, sr = librosa.load(librosa.example('trumpet'))
plt.figure(figsize=(10, 4))
librosa.display.waveshow(y, sr=sr)
plt.title("Waveform of Sample Audio")
plt.tight_layout()
plt.savefig("waveform.png", dpi=300)
plt.show()

```

## Error Handling

* **Missing or unsupported audio file:** `librosa.load()` raises an error (such as `FileNotFoundError` or a `soundfile` / `audioread` decoding error) if the target file does not exist or uses an unsupported codec. Verify file paths and ensure `ffmpeg` or `libsndfile` is installed when working with compressed formats like `.mp3`.
* **Headless / non-GUI environments:** In environments without an active display server (such as CI runners or SSH sessions), `plt.show()` may fail or block unless you save plots with `plt.savefig()` or configure a non-interactive backend (for example, `matplotlib.use("Agg")`).

## Dependencies

* **Python** (`3.8+`)
* **`librosa`** — Audio loading, sample handling, and `librosa.display.waveshow()` visualization
* **`matplotlib`** — Figure creation, titles, layout, and rendering (`plt.figure`, `plt.title`, `plt.show`, `plt.savefig`)

## License

This **PY Audio Visualization** project is open-source software licensed under the [MIT license](https://mit-license.org/).

```text
MIT License

Copyright (c) 2026 Ali Candan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for improvements, please `feel free to open an issue or submit a pull request on the GitHub repository.`

## Support

For any questions or support regarding **PY Audio Visualization**, you can refer to the project's GitHub repository or contact the author.
