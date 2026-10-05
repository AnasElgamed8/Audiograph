import subprocess

# import argparse
from pathlib import Path


def make_spectrogram(in_path: Path, out_path: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            in_path,
            "-lavfi",
            "showspectrumpic=s=1024x512:legend=1",
            "-update",
            "1",
            out_path,
        ],
        check=True,
    )


in_path = Path("""/home/Anas/Music/Music/40mP/41m/02 40mP - 恋愛裁判.ogg""")
out_path = Path("""/home/Anas/test.png""")
make_spectrogram(in_path, out_path)
print("done")
