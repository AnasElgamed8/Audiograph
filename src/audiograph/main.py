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


def get_pairs(in_path: Path, out_path: Path):
    final_pathes = {}
    # get all files in a dir, sorted
    for file in sorted(in_path.rglob("*")):
        # files only, and check the extension
        if not file.is_file() or (file.suffix.lower() not in AUDIO_EXTS):
            continue

        # path mirroring
        current_file = file.relative_to(in_path)
        out = out_path / current_file

        # append .png on top of the original file name
        final = out.with_name(out.name + ".png")

        # create pairs
        final_pathes[file] = final

    return final_pathes


in_path = Path("""/home/Anas/Music/Music/""")
out_path = Path("""/home/Anas/spectrograms""")
print("done")
