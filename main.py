"""Cutest Dog Picture Showdown entry.

Writes the AI-generated cute dog picture (dog.png, bundled in this repo)
to /output/entry.png, the path the competition gate checks.

Gate (from the bounty rules): /output/entry.png must be a whole PNG or
JPEG, at most 1 MiB (1,048,576 bytes) and at most 1024 x 1024 pixels.
This program verifies those limits with the standard library only, then
copies the bundled picture unchanged and reads it back to prove the
graded artifact is exactly the picture in this repo.
"""

import os
import shutil
import struct

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dog.png")
DST = "/output/entry.png"


def png_size(path):
    """Return (width, height) of a PNG using only the standard library."""
    with open(path, "rb") as f:
        header = f.read(33)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert header[12:16] == b"IHDR", "missing IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    size = os.path.getsize(SRC)
    assert size <= MAX_BYTES, f"dog.png is {size} bytes, limit is {MAX_BYTES}"
    width, height = png_size(SRC)
    assert width <= MAX_SIDE and height <= MAX_SIDE, (
        f"dog.png is {width}x{height}, limit is {MAX_SIDE}x{MAX_SIDE}"
    )
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Read-back verification: the graded artifact must be exactly this file.
    written_size = os.path.getsize(DST)
    assert written_size == size, "entry.png size differs from dog.png"
    with open(SRC, "rb") as a, open(DST, "rb") as b:
        assert a.read() == b.read(), "entry.png bytes differ from dog.png"
    w2, h2 = png_size(DST)
    assert (w2, h2) == (width, height), "entry.png dimensions differ"
    print(f"entry.png: {width}x{height} PNG, {written_size} bytes "
          f"(limits {MAX_SIDE}x{MAX_SIDE}, {MAX_BYTES} bytes)")


if __name__ == "__main__":
    main()
