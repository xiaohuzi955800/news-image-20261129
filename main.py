#!/usr/bin/env python3
"""Copy the 29 November world-news image to the scorer's output path.

Standard library only. No network, no environment reads, no dynamic
code: everything this program runs is in this repository. It copies
entry.png (beside this file) to /output/entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = "/output/entry.png"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, dst)
    # Fail loudly instead of silently shipping a truncated copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
