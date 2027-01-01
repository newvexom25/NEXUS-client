#!/usr/bin/env python3
"""Build the NEXUS CLIENT Bedrock add-on from tracked source files."""
from pathlib import Path
import json, random, zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "NEXUS_BP"
RP = ROOT / "NEXUS_RP"
OUT = ROOT / "dist"
SIZE = 1080

def make_starfield():
    folder = RP / "textures" / "ui"
    folder.mkdir(parents=True, exist_ok=True)
    for face in range(6):
        image = Image.new("RGB", (SIZE, SIZE), (1, 2, 5))
        draw = ImageDraw.Draw(image)
        rng = random.Random(20270101 + face * 7919)
        # A fuller but still distant-looking field: mostly one-pixel dim stars.
        for _ in range(530):
            x, y = rng.randrange(SIZE), rng.randrange(SIZE)
            v = rng.choices(
                [70, 84, 100, 118, 138, 160, 182],
                [12, 18, 24, 22, 14, 8, 2],
            )[0]
            draw.point((x, y), fill=(v, v, v))
        # Only a handful of slightly brighter points; no glow or colored effects.
        for _ in range(8):
            x, y = rng.randrange(SIZE), rng.randrange(SIZE)
            draw.point((x, y), fill=(205, 205, 210))
        image.save(folder / f"panorama_{face}.png", optimize=True)

def make_brand_assets():
    RP.mkdir(parents=True, exist_ok=True)
    icon = Image.new("RGB", (512, 512), (2, 4, 10))
    d = ImageDraw.Draw(icon)
    rng = random.Random(991)
    for _ in range(90):
        x, y = rng.randrange(512), rng.randrange(512)
        v = rng.randrange(75, 170)
        d.point((x, y), fill=(v, v, v))
    d.rectangle((40, 40, 472, 472), outline=(100, 110, 130), width=3)
    try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", 180)
    except OSError: font = ImageFont.load_default()
    d.text((256, 256), "N", fill=(225, 230, 240), font=font, anchor="mm")
    icon.save(BP / "pack_icon.png")
    icon.save(RP / "pack_icon.png")

    logo = Image.new("RGBA", (1024, 256), (0, 0, 0, 0))
    ld = ImageDraw.Draw(logo)
    try: lf = ImageFont.truetype("DejaVuSans-Bold.ttf", 116)
    except OSError: lf = ImageFont.load_default()
    ld.text((512, 128), "NEXUS CLIENT", fill=(235, 239, 247, 245), font=lf, anchor="mm")
    logo.save(RP / "textures" / "ui" / "nexus_logo.png")

def package():
    OUT.mkdir(exist_ok=True)
    for name, folder in [("NEXUS_CLIENT_0.2.1.mcaddon", ROOT), ("NEXUS_CLIENT_COSMIC_0.2.1.mcpack", RP)]:
        target = OUT / name
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            for path in folder.rglob("*"):
                if not path.is_file() or OUT in path.parents or ".git" in path.parts:
                    continue
                if name.endswith(".mcpack") and not path.is_relative_to(RP):
                    continue
                if name.endswith(".mcaddon") and path.is_relative_to(OUT):
                    continue
                arc = path.relative_to(folder if name.endswith(".mcpack") else ROOT)
                z.write(path, arc.as_posix())
        with zipfile.ZipFile(target) as z:
            assert z.testzip() is None, f"Corrupt archive: {target}"
        print(target)

if __name__ == "__main__":
    make_starfield()
    make_brand_assets()
    package()
