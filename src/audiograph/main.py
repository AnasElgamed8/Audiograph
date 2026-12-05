from pathlib import Path
import argparse
import audiograph
from audiograph.audiograph import Audiograph


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-i", "--input_dir", type=Path, help="directory/file to process", required=True
    )
    parser.add_argument(
        "-o",
        "--output_dir",
        type=Path,
        help="where to save the resulting images",
        required=True,
    )
    parser.add_argument(
        "-d", "--dry_run", help="Preview the program's actions", action="store_true"
    )

    args = parser.parse_args()

    ag = Audiograph(args.input_dir, args.output_dir, args.dry_run)


if __name__ == "__main__":
    main()
