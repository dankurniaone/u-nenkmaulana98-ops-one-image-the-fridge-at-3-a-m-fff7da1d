"""Write the fridge-at-3-a.m. entry image to the output directory.

The picture is a photo composite shipped with this repo as fridge.png:
a pepperoni slice diving tip-first into a bowl of tomato soup inside a
dark, lamp-lit fridge, with a cucumber slice floating in the soup like
a pool float. This program just copies that file to entry.png.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "fridge.png"
    if not source.is_file():
        raise FileNotFoundError(f"entry image missing: {source}")
    # An empty MAKEFUN_OUTPUT_DIR counts as unset; fall back to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
