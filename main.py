#!/usr/bin/env python3
"""Copy news.png (drawn by make_image.py) to the output directory.

Standard library only, no network. The source image is resolved from
this script's own directory, never from the current working directory,
so the program works when run from anywhere.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news.png")
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        sys.exit("news.png is over 1 MiB: %d bytes" % size)
    with open(SRC, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("news.png is not a PNG file")
    if header[12:16] != b"IHDR":
        sys.exit("news.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        sys.exit("news.png is not 1024x1024: %dx%d" % (width, height))
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote %s (%d bytes)" % (dst, size))


if __name__ == "__main__":
    main()
