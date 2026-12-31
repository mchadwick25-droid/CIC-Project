#!/usr/bin/env python3
"""Make the small webp copies of the card portraits, from the originals.

Each original in cic-website/assets/portraits/ gets one webp per size, scaled
so its shorter side is the size (never enlarged), keeping its shape:

  thumb/  192 px  the deck strip and the fallback
  card/   480 px  the face of a card

Run it after a portrait is added or changed, then run
`python3 -m engine.m6.cli sync` so data/chooser.json names the new files.
Pillow only; nothing is sent anywhere.

Usage:
  make_portrait_webps.py              write both sizes (replaces what is there)
  make_portrait_webps.py --only card  write one size
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image

PORTRAITS = Path(__file__).resolve().parent.parent / "cic-website" / "assets" / "portraits"
SIZES = {"thumb": 192, "card": 480}
ORIGINALS = (".png", ".jpg", ".jpeg")


def make(source: Path, side: int, target: Path) -> tuple[int, int]:
    with Image.open(source) as opened:
        image = opened.convert("RGB")
    width, height = image.size
    scale = min(1.0, side / min(width, height))
    if scale < 1.0:
        image = image.resize((round(width * scale), round(height * scale)), Image.LANCZOS)
    target.parent.mkdir(exist_ok=True)
    image.save(target, "WEBP", quality=80, method=6)
    return image.size


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--only", choices=sorted(SIZES), help="write one size only")
    args = parser.parse_args(argv)
    sizes = {args.only: SIZES[args.only]} if args.only else SIZES
    originals = sorted(p for p in PORTRAITS.iterdir() if p.suffix.lower() in ORIGINALS)
    if not originals:
        print("no portraits found", file=sys.stderr)
        return 1
    for source in originals:
        for folder, side in sizes.items():
            target = PORTRAITS / folder / (source.stem + ".webp")
            width, height = make(source, side, target)
            print(f"{folder}/{target.name} {width}x{height} {target.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
