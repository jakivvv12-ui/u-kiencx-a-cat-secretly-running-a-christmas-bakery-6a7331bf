#!/usr/bin/env python3
"""Write entry.png: a cat secretly running a Christmas bakery.

The picture (1024x1024, no text) ships beside this file as entry.png;
this program copies it into the output directory the harness provides.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find_source() -> str:
    """Locate entry.png beside this file, else in the working directory."""
    for base in (HERE, os.getcwd()):
        candidate = os.path.join(base, "entry.png")
        if os.path.isfile(candidate):
            return candidate
    return os.path.join(HERE, "entry.png")


SOURCE = find_source()


def check_png(path: str) -> None:
    """Fail loudly unless path is a 1024x1024 PNG of at most 1 MiB."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, want 1024x1024")
    if os.path.getsize(path) > 1024 * 1024:
        raise ValueError("entry.png exceeds 1 MiB")


def main() -> int:
    check_png(SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
