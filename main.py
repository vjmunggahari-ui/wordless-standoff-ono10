#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture to /output/entry.png (OUTPUT_DIR overrides the
directory for local testing). The picture is a golden-hour western duel
on a living-room rug: a round robot vacuum in a tiny cowboy hat, side
bristles raised like a gunslinger's twitching hand, faces one lone
red-striped sock standing defiant in its own cowboy hat, a dust-bunny
tumbleweed rolling between them. No text anywhere in the image.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_gate(path: str) -> None:
    """Read the written file back and assert the competition gate:
    a whole PNG, at most 1 MiB and at most 1024x1024 pixels."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert data.startswith(PNG_SIGNATURE), "not a PNG"
    assert len(data) <= MAX_BYTES, f"too large: {len(data)} bytes"
    # IHDR is the first chunk: width and height are big-endian uint32
    # at bytes 16..24, right after signature, length and chunk type.
    assert data[12:16] == b"IHDR", "missing IHDR"
    width, height = struct.unpack(">II", data[16:24])
    assert 0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE, (width, height)
    assert data.rstrip().endswith(b"IEND\xaeB`\x82"), "truncated PNG"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), dest)
    check_gate(dest)


if __name__ == "__main__":
    main()
