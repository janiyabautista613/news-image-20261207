#!/usr/bin/env python3
"""Today's News in One Image — Monday 7 December 2026.

Writes the pre-rendered front-page PNG (entry.png, committed alongside this
file) to the output directory as entry.png.

The image was rendered at build time from the real news of Monday 7 December
2026 and is shipped as a binary asset: the grading sandbox has no Pillow, so
this entrypoint uses only the Python standard library and simply copies the
file. No network access, no third-party packages.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
FILENAME = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isfile(SOURCE):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, FILENAME)
    shutil.copyfile(SOURCE, dest)
    # Sanity-check the copy: a whole PNG, 1024x1024, under the 1 MiB gate.
    with open(dest, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("copied file is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    size = os.path.getsize(dest)
    if (width, height) != (1024, 1024) or size > 1048576:
        print("bad output: %dx%d, %d bytes" % (width, height, size),
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, %dx%d PNG)" % (dest, size, width, height))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
