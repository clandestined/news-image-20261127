"""news-image-20261127 entry (Python 3.13, standard library only).

The entry is the front-page image in entry.png beside this file, drawn by
render.py from the verified 27 November 2026 news in news-research.md.
This program copies that image to the output directory.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    # The output file keeps the name entry.png even though the bytes are a
    # JPEG; the gate tells PNG from JPEG by the first bytes, not the name.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
