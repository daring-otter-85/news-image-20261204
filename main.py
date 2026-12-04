"""news-image-20261204 entry: copy the pre-rendered front page to the output dir.

The image (entry.png, beside this file) was rendered locally in this session.
The scoring container has no network and no third-party packages, so this
program uses only the Python standard library: it copies one file.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path):
    """Gate limits from the file's own bytes: PNG signature, IHDR size, byte cap."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return ["entry.png is not a PNG"]
    if head[12:16] != b"IHDR":
        return ["entry.png has no IHDR chunk"]
    width, height = struct.unpack(">II", head[16:24])
    problems = []
    if width > MAX_SIDE or height > MAX_SIDE:
        problems.append("entry.png is %dx%d (max %dx%d)"
                        % (width, height, MAX_SIDE, MAX_SIDE))
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append("entry.png is %d bytes (max %d)" % (size, MAX_BYTES))
    return problems


def main():
    problems = check_png(SRC)
    if problems:
        for line in problems:
            print("gate:", line, file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(DST) != os.path.getsize(SRC):
        print("copy incomplete", file=sys.stderr)
        return 1
    print("entry.png copied to", OUT_DIR)
    return 0


if __name__ == "__main__":
    sys.exit(main())
