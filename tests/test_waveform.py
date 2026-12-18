from pathlib import Path
import runpy
import matplotlib.pyplot as plt


def test_waveform_script_runs_headless(monkeypatch):
    shown = []

    def fake_show(*args, **kwargs):
        shown.append(True)
        plt.close("all")

    monkeypatch.setattr(plt, "show", fake_show)

    script_path = Path(__file__).resolve().parent.parent / "py-audio-visualization.py"
    runpy.run_path(str(script_path), run_name="__main__")

    assert shown == [True]
