import subprocess

# import argparse
from pathlib import Path


def peg(input: Path, output: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-i",
            input,
            "-lavfi",
            "showspectrumpic=s=1024x512:legend=1",
            output,
        ],
        check=True,
    )


input = Path("""/home/Anas/Music/Music/40mP/41m/02 40mP - 恋愛裁判.ogg""")
output = Path("""/home/Anas/test.png""")
peg(input, output)
print("done")
