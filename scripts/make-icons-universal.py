# -*- coding: utf-8 -*-
"""Ikon aplikasi universal v1.2.0: kalkulator (tanpa nama/logo perusahaan)."""
from PIL import Image, ImageDraw
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 1024
NAVY = (15, 23, 42, 255)
AMBER = (245, 158, 11, 255)
DARK = (15, 23, 42, 255)
WHITE = (255, 255, 255, 255)

img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
# tile
d.rounded_rectangle([48, 48, S - 48, S - 48], radius=200, fill=NAVY)
# bodi kalkulator
x0, y0, x1, y1 = 300, 210, 724, 830
d.rounded_rectangle([x0, y0, x1, y1], radius=56, fill=AMBER)
# layar
d.rounded_rectangle([x0 + 48, y0 + 48, x1 - 48, y0 + 150], radius=28, fill=DARK)
# tombol 3x3
for r in range(3):
    for c in range(3):
        bx = x0 + 64 + c * 118
        by = y0 + 190 + r * 128
        d.rounded_rectangle([bx, by, bx + 82, by + 82], radius=22,
                            fill=DARK if (r + c) % 2 == 0 else WHITE)
# tanda + dan = kecil di layar (putih)
d.rectangle([x0 + 82, y0 + 84, x0 + 164, y0 + 114], fill=WHITE)
d.rectangle([x0 + 112, y0 + 54, x0 + 142, y0 + 144], fill=WHITE)
# = di kanan layar
d.rectangle([x1 - 190, y0 + 80, x1 - 106, y0 + 94], fill=WHITE)
d.rectangle([x1 - 190, y0 + 114, x1 - 106, y0 + 128], fill=WHITE)

def save(path, size):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.resize((size, size), Image.LANCZOS).save(path)

def backup(path):
    if os.path.exists(path):
        shutil.copy2(path, path + '.bak-prev')

# --- build icon (Windows/NSIS) ---
for p in ['build/icon.png']:
    backup(os.path.join(ROOT, p))
master = os.path.join(ROOT, 'build/icon.png')
img.save(master)
backup(os.path.join(ROOT, 'build/icon.ico'))
img.save(os.path.join(ROOT, 'build/icon.ico'),
         sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])

# --- web icons ---
for name, size in [('icon-512.png', 512), ('icon-192.png', 192), ('icon-180.png', 180),
                   ('icon-32.png', 32), ('icon-16.png', 16)]:
    p = os.path.join(ROOT, 'www/assets/icons', name)
    backup(p)
    save(p, size)

# --- Android density icons (www copy + mipmap) ---
dens = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
fg = {'mdpi': 108, 'hdpi': 162, 'xhdpi': 216, 'xxhdpi': 324, 'xxxhdpi': 432}
for tag, px in dens.items():
    save(os.path.join(ROOT, 'www/assets/icons/android', f'ic_launcher-{tag}.png'), px)
    save(os.path.join(ROOT, 'www/assets/icons/android', f'ic_launcher_background-{tag}.png'), px)
    save(os.path.join(ROOT, 'www/assets/icons/android', f'ic_launcher_foreground-{tag}.png'), fg[tag])
    mdir = os.path.join(ROOT, 'android/app/src/main/res', f'mipmap-{tag}')
    for fn in ['ic_launcher.png', 'ic_launcher_round.png', 'ic_launcher_background.png']:
        save(os.path.join(mdir, fn), px)
    save(os.path.join(mdir, 'ic_launcher_foreground.png'), fg[tag])

# preview strip 256/128/64/16 untuk pengecekan visual
strip = Image.new('RGBA', (256 + 128 + 64 + 16 + 30, 256), (240, 240, 240, 255))
x = 0
for s in [256, 128, 64, 16]:
    strip.alpha_composite(img.resize((s, s), Image.LANCZOS), (x, 0))
    x += s + 10
strip.save(os.path.join(ROOT, 'build/icon-preview-strip.png'))
print('icons OK: build/icon.png, build/icon.ico, www/assets/icons, android mipmap')
