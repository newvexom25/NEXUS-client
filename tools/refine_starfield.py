#!/usr/bin/env python3
"""Add a subtle layer of distant stars to an existing NEXUS resource-pack panorama.

Usage:
  python tools/refine_starfield.py NEXUS_RP/textures/ui

Requires Pillow. The operation preserves the original stars and adds deterministic,
single-pixel, low-intensity neutral-white stars to each panorama face.
"""
from pathlib import Path
import random
import sys
from PIL import Image, ImageDraw

def refine(folder: Path, count: int = 330) -> None:
    for face in range(6):
        path = folder / f"panorama_{face}.png"
        image = Image.open(path).convert("RGB")
        pixels = image.load()
        candidates = [
            (x, y)
            for y in range(2, image.height - 2)
            for x in range(2, image.width - 2)
            if max(pixels[x, y]) <= 12
        ]
        rng = random.Random(20270101 + face * 7919)
        points = rng.sample(candidates, min(count, len(candidates)))
        draw = ImageDraw.Draw(image)
        for x, y in points:
            value = rng.choices(
                [70, 84, 100, 118, 138, 160, 182],
                [12, 18, 24, 22, 14, 8, 2],
            )[0]
            draw.point((x, y), fill=(value, value, value))
        image.save(path, format="PNG", optimize=True)
        print(f"Updated {path}")

if __name__ == "__main__":
    refine(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("NEXUS_RP/textures/ui"))
