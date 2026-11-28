#!/usr/bin/env python3
"""main.py — entrypoint for news-image-20261127 round 8.
Copies the pre-rendered entry.png (built by render_r8.py, deterministic)
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Standard library only; no network; byte-identical output every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"copied {src} -> {dst}")


if __name__ == "__main__":
    sys.exit(main())
