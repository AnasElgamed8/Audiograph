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


class audiograph:
    def __init__(self, in_path: Path, out_path: Path) -> None:
        self.in_path = in_path
        self.out_path = out_path
        self.pairs = self._get_pairs()

    def _get_pairs(self):
        final_paths = {}
        # get all files in a dir, sorted
        for file in sorted(self.in_path.rglob("*")):
            # files only, and check the extension
            if not file.is_file() or (file.suffix.lower() not in AUDIO_EXTS):
                continue

            # path mirroring
            current_file = file.relative_to(self.in_path)
            out = out_path / current_file

            # append .png on top of the original file name
            final = out.with_name(out.name + ".png")

            # create pairs
            final_paths[file] = final

        return final_paths

    def dry_run(self):
        for src, dst in self.pairs.items():
            print(f"{src} -> {dst}")

    def run(self):
        for src, dst in self.pairs.items():
            Path.mkdir(dst.parent, parents=True, exist_ok=True)
            make_spectrogram(src, dst)


in_path = Path("""/home/Anas/Music/Music/""")
out_path = Path("""/home/Anas/spectrograms""")
print("done")
