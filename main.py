#!/usr/bin/env python3
"""Write the Dec 4, 2026 world-news image to /output/entry.png.

Deterministic, no network: copies the bundled asset.png byte-for-byte.
Running it twice writes exactly the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "asset.png")
DST = "/output/entry.png"

def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)

if __name__ == "__main__":
    main()
