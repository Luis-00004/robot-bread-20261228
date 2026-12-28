#!/usr/bin/env python3
"""It Rose Too Well - a tiny flour-dusted kitchen robot lifted off the floor
by its own hilariously lopsided, over-risen sourdough loaf.

The 1024x1024 illustration was drawn deterministically at build time and
is committed alongside this program as entry.png. Per the bounty rules,
this stdlib-only program copies that committed image out unchanged to
/output/entry.png (falling back to a relative output/entry.png when
/output does not exist), so grading needs no third-party packages and
every run produces byte-identical output.
"""
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png_header(path):
    """Verify the committed image is a 1024x1024 PNG using only its header."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        sys.exit(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        sys.exit(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        sys.exit(
            f"{path} is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        sys.exit("entry.png not found next to main.py")
    width, height = check_png_header(source)
    if os.path.isdir("/output"):
        dest = "/output/entry.png"
    else:
        os.makedirs("output", exist_ok=True)
        dest = os.path.join("output", "entry.png")
    shutil.copyfile(source, dest)
    print(
        f"wrote {dest} ({width}x{height} PNG, "
        f"{os.path.getsize(dest)} bytes, copied unchanged)"
    )


if __name__ == "__main__":
    main()
