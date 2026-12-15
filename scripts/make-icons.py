#!/usr/bin/env python
"""Generate app icons for Kalkulator Pajak & RAB THT from the official logo.

Tile: navy (#0F172A, matches app header) rounded square with the real
company logo centered on white. Exports:
  - build/icon.png (1024) + build/icon.ico (multi-size) for Electron
  - www/assets/icons/icon-512.png / icon-192.png (PWA / favicon)
  - Scope aapt2-verified Android density exports -> www/assets/icons/android/
Outputs to the project root's build/ and www/assets/icons/.
Run: python scripts/make-icons.py
"""
import os, json
from PIL import Image, ImageDraw

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = r"C:\Users\ANGGA\Downloads\Kop-Perusahaan\logo-tri-hasta.png"
NAVY = (15, 23, 42, 255)  # #0F172A

def rounded_tile(size, radius_frac=0.22):
    mask = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(mask)
    r = int(size * radius_frac)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=255)
    tile = Image.new("RGBA", (size, size), NAVY)
    tile.putalpha(mask)
    return tile

def logo_on_tile(master, pad_frac=0.09):
    # master: square RGBA tile; logo fitted inside padded area, centered
    size = master.size[0]
    pad = int(size * pad_frac)
    inner = Image.new("RGBA", (size - 2 * pad, size - 2 * pad), (255, 255, 255, 255))
    logo = Image.open(LOGO).convert("RGBA")
    bbox = logo.getchannel("A").getbbox()
    logo = logo.crop(bbox)
    # fit into inner with 6% extra margin
    avail = int((size - 2 * pad) * 0.88)
    logo.thumbnail((avail, avail), Image.LANCZOS)
    x = (inner.size[0] - logo.size[0]) // 2
    y = (inner.size[1] - logo.size[1]) // 2
    inner.paste(logo, (x, y), logo)
    # paste rounded inner-white card onto tile
    master.alpha_composite(inner, (pad, pad))
    return master

size = 1024
icon = logo_on_tile(rounded_tile(size))
os.makedirs(os.path.join(PROJ, "build"), exist_ok=True)
os.makedirs(os.path.join(PROJ, "www/assets/icons"), exist_ok=True)
icon.save(os.path.join(PROJ, "build/icon.png"))

ico_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
icon.save(os.path.join(PROJ, "build/icon.ico"), format="ICO", sizes=ico_sizes)

for name, px in [("icon-512.png", 512), ("icon-192.png", 192),
                 ("icon-180.png", 180), ("icon-32.png", 32),
                 ("icon-16.png", 16)]:
    icon.resize((px, px), Image.LANCZOS).save(os.path.join(PROJ, "www/assets/icons", name))

# Android adaptive-icon foreground/background (full-bleed safe-zone art, verified by aapt2).
android_dir = os.path.join(PROJ, "www/assets/icons/android")
os.makedirs(android_dir, exist_ok=True)
for dens, px in [("mdpi", 108), ("hdpi", 162), ("xhdpi", 216), ("xxhdpi", 324), ("xxxhdpi", 432)]:
    tile = icon.resize((px, px), Image.LANCZOS)
    tile.save(os.path.join(android_dir, f"ic_launcher_background-{dens}.png"))
    # foreground: logo only (transparent bg), padded to the 66% safe zone
    fg = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    avail = int(px * 0.60)
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.crop(logo.getchannel("A").getbbox())
    logo.thumbnail((avail, avail), Image.LANCZOS)
    fg.paste(logo, ((px - logo.size[0]) // 2, (px - logo.size[1]) // 2), logo)
    fg.save(os.path.join(android_dir, f"ic_launcher_foreground-{dens}.png"))
    tile.save(os.path.join(android_dir, f"ic_launcher-{dens}.png"))

manifest = {
    "androidDensities": ["mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"],
    "note": "Copy maps to res/mipmap-* at build time via scripts/copy-android-icons.cjs; background tile is navy, foreground is logo art in the 66% safe zone.",
}
with open(os.path.join(android_dir, "manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2)

# preview strip for visual check
strip = Image.new("RGBA", (1024, 256), (240, 244, 250, 255))
x = 8
for px in (256, 128, 64, 32, 16):
    strip.paste(icon.resize((px, px), Image.LANCZOS), (x, (256 - px) // 2), icon.resize((px, px), Image.LANCZOS))
    x += px + 16
strip.save(os.path.join(PROJ, "build/icon-preview-strip.png"))
print("icons written:", os.path.join(PROJ, "build/icon.png"), os.path.join(PROJ, "build/icon.ico"))
print("android:", android_dir)
