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


AUDIO_EXTS = {".flac", ".mp3", ".ogg"}


def dry_run(in_path: Path, out_path: Path):
    for file in in_path.rglob("*"):
        if not file.is_file() or (file.suffix.lower() not in AUDIO_EXTS):
            continue

        current_file = file.relative_to(in_path)
        out = out_path / current_file
        final = out.with_name(out.name + ".png")
        print(f"{file} -> {final} ")


in_path = Path("""/home/Anas/Music/Music/""")
out_path = Path("""/home/Anas/spectrograms""")
dry_run(in_path, out_path)
print("done")
