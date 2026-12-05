#!/usr/bin/env python3
"""Put the finished front page where the judge will find it.

The picture was drawn in advance (draw_entry.py, one folder up, using
Pillow) and saved here as entry.png. This program moves an exact copy
of those bytes to the grading location and checks the copy by size, so
both grading runs see the identical image. Only the standard library is
used, which is all the grader's bare Python 3.13 provides.

Built for the news-image-20261205 bounty. Entries close 7 Dec 2026 at
07:00 WIB, and the grader runs this program twice on identical bytes.
"""

import os
import shutil
import sys


def output_path(home):
    """Decide the destination: env override, /output, or beside us."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return os.path.join(wanted, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(home, "entry.png")


def deliver(source, target):
    """Copy and size-check; 0 means the judge got an exact copy."""
    if os.path.abspath(source) == os.path.abspath(target):
        print("already delivered:", target, os.path.getsize(target))
        return 0
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, target)
    if os.path.getsize(source) != os.path.getsize(target):
        print("copy size differs after writing", file=sys.stderr)
        return 1
    print("placed", target, os.path.getsize(target))
    return 0


def main():
    home = os.path.dirname(os.path.abspath(__file__))
    return deliver(os.path.join(home, "entry.png"), output_path(home))


if __name__ == "__main__":
    sys.exit(main())
