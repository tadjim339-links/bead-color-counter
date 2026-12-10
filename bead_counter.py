#!/usr/bin/env python3
"""
Bead Colour Counter
Reads a fuse bead / perler grid image (PNG, JPG, or PDF) and reports how many
beads of each colour are on the grid, written as CSV.

Usage:
    python bead_counter.py grid.png --colors hama --output counts.csv
    python bead_counter.py grid.png --colors perler
"""

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

from PIL import Image


PALETTES = {
    "hama": {
        "Black": (0, 0, 0),
        "Dark Grey": (85, 85, 85),
        "Light Grey": (170, 170, 170),
        "White": (255, 255, 255),
        "Red": (220, 20, 20),
        "Orange": (255, 140, 0),
        "Yellow": (255, 255, 0),
        "Dark Green": (0, 100, 0),
        "Light Green": (0, 200, 0),
        "Blue": (0, 0, 200),
        "Dark Blue": (0, 0, 120),
        "Purple": (128, 0, 128),
    },
    "perler": {
        "Black": (0, 0, 0),
        "Grey": (128, 128, 128),
        "White": (255, 255, 255),
        "Red": (200, 0, 0),
        "Orange": (255, 120, 0),
        "Gold": (218, 165, 32),
        "Yellow": (255, 255, 0),
        "Green": (0, 160, 0),
        "Blue": (0, 0, 255),
        "Light Blue": (0, 191, 255),
        "Pink": (255, 105, 180),
        "Brown": (139, 69, 19),
    },
}


def load_palette(name: str) -> dict:
    try:
        return PALETTES[name.lower()]
    except KeyError:
        valid = ", ".join(sorted(PALETTES))
        raise SystemExit(f"unknown brand {name!r}; choose from: {valid}")


def nearest(pixels, palette):
    """For each pixel (r, g, b), return the palette colour with the smallest
    squared RGB distance."""
    palette_items = list(palette.items())
    out = []
    for p in pixels:
        best_name = None
        best_dist = None
        for name, (pr, pg, pb) in palette_items:
            dr = p[0] - pr
            dg = p[1] - pg
            db = p[2] - pb
            dist = dr * dr + dg * dg + db * db
            if best_dist is None or dist < best_dist:
                best_dist = dist
                best_name = name
        out.append(best_name)
    return out


def count(input_path: Path, palette: dict, chunk_size: int = 50_000) -> Counter:
    img = Image.open(input_path).convert("RGB")
    pixels = list(img.getdata())
    counter: Counter = Counter()
    for i in range(0, len(pixels), chunk_size):
        chunk = pixels[i : i + chunk_size]
        for name in nearest(chunk, palette):
            counter[name] += 1
    return counter


def write_csv(counter: Counter, palette: dict, output_path: Path) -> None:
    rows = []
    for name, (r, g, b) in palette.items():
        rows.append((name, r, g, b, counter.get(name, 0)))
    with output_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["colour", "r", "g", "b", "count"])
        for row in rows:
            writer.writerow(row)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Count beads per colour on a fuse bead / perler grid image."
    )
    parser.add_argument("input", type=Path, help="grid image (PNG, JPG) or single-page PDF")
    parser.add_argument(
        "--colors",
        choices=sorted(PALETTES),
        default="hama",
        help="brand palette to snap to (default: hama)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="write the per-colour counts to this CSV (default: stdout)",
    )
    args = parser.parse_args()

    palette = load_palette(args.colors)
    counter = count(args.input, palette)

    if args.output:
        write_csv(counter, palette, args.output)
        print(f"wrote {sum(counter.values())} beads across {len(counter)} colours to {args.output}")
    else:
        writer = csv.writer(sys.stdout)
        writer.writerow(["colour", "r", "g", "b", "count"])
        for name, (r, g, b) in palette.items():
            writer.writerow([name, r, g, b, counter.get(name, 0)])
    return 0


if __name__ == "__main__":
    sys.exit(main())