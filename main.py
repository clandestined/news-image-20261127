#!/usr/bin/env python3
"""Entrypoint: place the finished front page where the grader looks.

The image is drawn by render.py and stored in this repository as
entry.png. This program only copies that file into the output folder
the grader provides, so both grading runs see the same bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(target, "entry.png")
    shutil.copyfile(src, dst)
    print("copied entry.png to %s" % dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
