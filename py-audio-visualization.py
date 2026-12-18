import librosa
import librosa.display
import matplotlib.pyplot as plt

def plot_waveform(audio_path=None, output_path=None, show=True):
    source = librosa.example("trumpet") if audio_path is None else audio_path
    y, sr = librosa.load(source)

    plt.figure(figsize=(10, 4))
    librosa.display.waveshow(y, sr=sr)
    plt.title("Waveform of Sample Audio")
    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=300)
    if show:
        plt.show()
    plt.close("all")

if __name__ == "__main__":
    plot_waveform()
