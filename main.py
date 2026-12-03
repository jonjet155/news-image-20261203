#!/usr/bin/env python3
"""news-image-20261203 entry: copy the pre-built entry.png to the output dir.

Standard library only. Deterministic: the same bytes are written on every run.
The image itself (entry.png) was drawn in-session by draw.py, a pure-stdlib
Python program that renders the whole front page with a stroke vector font and
a hand-written PNG encoder (zlib + struct). No network, no fonts on disk.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(out, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
