"""One Image: The Fridge at 3 A.M. (round 2)

A 3 a.m. courtroom inside the fridge. A Swiss cheese judge in a legal
wig presides over a rotting strawberry defendant, with a carton of
eggs as the jury, lit by the fridge light in the dark kitchen.

The image is a composite of freely licensed Wikimedia Commons photos
(credits in README.md). This script copies the bundled PNG to the
output directory as entry.png.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "fridge.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"bundled image missing: {src}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
