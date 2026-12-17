#!/usr/bin/env python3
"""Sofa Fluff Denial entry: copy the shipped PNG to the output directory.

The artwork (entry.png, 1024x1024) lives beside this file in the
repository. The program reads it via __file__ so it works wherever the
grader unpacks the repo, and writes it to $MAKEFUN_OUTPUT_DIR (falling
back to /output) as entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
