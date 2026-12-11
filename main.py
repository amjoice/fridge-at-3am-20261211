#!/usr/bin/env python3
"""Caught at the 3 A.M. Leftovers' Poker Game.

Writes one image (1024x1024 PNG) to /output/entry.png: the fridge door has
just opened at 3 a.m. and caught the food mid-poker-game around an upturned
bottle-cap table, playing for the missing cake slice.

Pure standard library: the pre-rendered entry.png shipped in this repo
(drawn by render_entry.py) is copied to the output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
