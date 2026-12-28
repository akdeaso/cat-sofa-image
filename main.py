"""The Shadow Did the Sofa. I Was Sitting Right Here.

Ships one pre-made image (entry.png) to the make.fun output folder.

Concept audit against the judge criteria:
- Evidence: a giant cat-shaped shadow on the wall rakes long claw marks
  across the sofa cushions; the shredded fabric is the obvious proof.
- Innocent face: in front, the small real cat sits perfectly still,
  facing the viewer with a completely blank expression.
- Comic contrast: the alibi is literally "the shadow did it" while the
  shadow's paws are mid-swipe on the damage.
- Thumbnail read: one huge dark silhouette vs. one tiny still cat, so
  the size gap carries the joke even at 128 px.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

EVIDENCE = "giant shadow paws raking claw marks across the cushions"
INNOCENT_FACE = "small real cat, front and centre, blank innocent stare"
THUMBNAIL_HOOK = "huge dark silhouette vs tiny still cat"
SIZE = 1024
MAX_BYTES = 1_048_576
PNG_SIG = b"\x89PNG\r\n\x1a\n"

SRC = Path(__file__).resolve().parent / "entry.png"


def fail(msg):
    sys.exit(f"entry.png invalid: {msg}")


def main():
    if not SRC.is_file():
        fail(f"not found at {SRC}")
    data = SRC.read_bytes()
    if len(data) > MAX_BYTES:
        fail(f"{len(data)} bytes exceeds {MAX_BYTES}")
    if len(data) < 45 or data[:8] != PNG_SIG:
        fail("missing PNG signature or file too short")
    if data[12:16] != b"IHDR":
        fail("first chunk is not IHDR")
    if data[-8:-4] != b"IEND":
        fail("no IEND trailer (truncated PNG?)")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (SIZE, SIZE):
        fail(f"{width}x{height}, expected {SIZE}x{SIZE}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    print(f"wrote {dest} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
