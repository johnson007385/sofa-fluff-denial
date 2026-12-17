#!/usr/bin/env python3
"""Sofa Fluff Denial entry.

Writes the finished 1024x1024 picture to /output/entry.png.

The picture itself ships in this repository as assets/entry.jpg (a JPEG;
the competition gate accepts a whole PNG or JPEG at that path, at most
1 MiB and exactly 1024 by 1024). This program validates the asset with
the standard library only -- JPEG signature, frame dimensions and size
cap -- then copies it byte for byte to the output path, so every run
produces the identical file: a golden retriever sitting proudly amid
exploded sofa cushion fluff, fluff on its head like a wig, one paw
raised, asking "What cushion?".
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate cap
EXPECTED = (1024, 1024)


def jpeg_dimensions(data):
    """Return (width, height) from the first JPEG start-of-frame segment."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("asset is not a JPEG (missing SOI marker)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment at offset %d" % pos)
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0 / SOF1 / SOF2
            if pos + 9 > len(data):
                raise ValueError("truncated JPEG start-of-frame segment")
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker == 0xD9 or marker == 0xDA:  # EOI / SOS before any SOF
            break
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            raise ValueError("corrupt JPEG segment length at offset %d" % pos)
        pos += 2 + length
    raise ValueError("no JPEG start-of-frame segment found")


def load_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "assets", "entry.jpg")
    with open(path, "rb") as handle:
        data = handle.read()
    # Gate checks, in order: non-empty, size cap, JPEG frame size, EOI.
    # Failing any of them must abort before anything is written.
    if not data:
        raise ValueError("asset is empty")
    if len(data) > MAX_BYTES:
        raise ValueError("asset is %d bytes, over the 1 MiB cap" % len(data))
    dims = jpeg_dimensions(data)
    if dims != EXPECTED:
        raise ValueError("asset is %dx%d, expected 1024x1024" % dims)
    if data[-2:] != b"\xff\xd9":
        raise ValueError("asset is truncated (missing EOI marker)")
    return data


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.png"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.png")


def main():
    data = load_asset()
    target = output_path()
    tmp = target + ".tmp"
    with open(tmp, "wb") as handle:
        handle.write(data)
    os.replace(tmp, target)
    print("wrote %s (%d bytes, 1024x1024 JPEG)" % (target, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
