#!/usr/bin/env python3
"""Build the NEXUS CLIENT Bedrock add-on from tracked source files."""
from pathlib import Path
import random, zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BP, RP = ROOT / "NEXUS_BP", ROOT / "NEXUS_RP"
OUT, SIZE = ROOT / "dist", 1080

def make_starfield():
    folder = RP / "textures" / "ui"
    folder.mkdir(parents=True, exist_ok=True)
    for face in range(6):
        image = Image.new("RGB", (SIZE, SIZE), (1, 2, 5))
        draw = ImageDraw.Draw(image)
        rng = random.Random(20270101 + face * 7919)
        for _ in range(530):
            x, y = rng.randrange(SIZE), rng.randrange(SIZE)
            v = rng.choices([70, 84, 100, 118, 138, 160, 182],
                            [12, 18, 24, 22, 14, 8, 2])[0]
            draw.point((x, y), fill=(v, v, v))
        for _ in range(8):
            x, y = rng.randrange(SIZE), rng.randrange(SIZE)
            draw.point((x, y), fill=(205, 205, 210))
        image.save(folder / f"panorama_{face}.png", optimize=True)

def make_brand_assets():
    for folder in (BP, RP):
        folder.mkdir(parents=True, exist_ok=True)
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
        icon.save(folder / "pack_icon.png")
    logo = Image.new("RGBA", (1024, 256), (0, 0, 0, 0))
    d = ImageDraw.Draw(logo)
    try: font = ImageFont.truetype("DejaVuSans-Bold.ttf", 116)
    except OSError: font = ImageFont.load_default()
    d.text((512, 128), "NEXUS CLIENT", fill=(235, 239, 247, 245), font=font, anchor="mm")
    logo.save(RP / "textures" / "ui" / "nexus_logo.png")

def write_zip(target, roots):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for prefix, folder in roots:
            for path in folder.rglob("*"):
                if path.is_file():
                    z.write(path, (Path(prefix) / path.relative_to(folder)).as_posix())
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None, f"Corrupt archive: {target}"
    print(target)

if __name__ == "__main__":
    make_starfield()
    make_brand_assets()
    OUT.mkdir(exist_ok=True)
    write_zip(OUT / "NEXUS_CLIENT_0.2.1.mcaddon",
              [("NEXUS_BP", BP), ("NEXUS_RP", RP)])
    write_zip(OUT / "NEXUS_CLIENT_COSMIC_0.2.1.mcpack", [("", RP)])
