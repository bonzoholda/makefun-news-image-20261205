#!/usr/bin/env python3
"""Hand the entry image to the grader.

The image itself is drawn beforehand (see draw_entry.py in the parent
folder) and stored in this repository as entry.png; the judge sees
exactly those bytes. This program only copies them to the output
location, byte for byte, so the two grader runs produce identical
output. Standard library only: the grader runs bare Python 3.13.

Entry for the news-image-20261205 bounty (closes 7 Dec 2026 07:00 WIB).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = os.path.join(out_dir, "entry.png")
    elif os.path.isdir("/output"):
        target = "/output/entry.png"
    else:
        target = os.path.join(here, "entry.png")
    if os.path.abspath(target) == os.path.abspath(src):
        print("already in place:", target, os.path.getsize(target))
        return 0
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    shutil.copyfile(src, target)
    if os.path.getsize(src) != os.path.getsize(target):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print("wrote", target, os.path.getsize(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
