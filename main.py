"""The Fridge at 3 A.M. — round 3.

Half a lemon sunbathing under the fridge light at 3 a.m., heart
sunglasses on, blue cocktail umbrella up. Composite of freely licensed
Wikimedia Commons photos (credits in README), CC BY-SA 4.0.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "fridge.png")
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
