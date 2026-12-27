#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

The joke is a two-actor contradiction in a single frame. In the
foreground an orange tabby sits beside the sofa with wide, blameless
eyes and its paws neatly together. Behind it, its own giant shadow
fills the wall, rearing up and raking both claws through the cushion
while stuffing explodes out of the teal sofa. The face says one story;
the shadow and the wreckage tell the other. No text, no panels: the
contrast has to land at thumbnail size, so the cat, the shadow and the
shredded cushion are each staged at frame scale.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def png_dimensions(data):
    """Return (width, height) from a PNG IHDR chunk, or None."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    dimensions = png_dimensions(data)
    if dimensions is None or b"IEND" not in data[-16:]:
        sys.exit("entry.png is not a whole PNG")
    width, height = dimensions
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"entry.png is {width}x{height}, over the 1024px gate")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
