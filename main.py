#!/usr/bin/env python3
"""Sum up 5 December 2026's world news in one image.

Writes the entry image to /output/entry.png.

Deterministic: the output is the bundled image, stored as base64 text
(entry.png.b64) and decoded here. No network, no randomness, no clock:
both runs write the same bytes.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(SRC, "rb") as fh:
        data = base64.b64decode(fh.read())
    with open(DST, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
