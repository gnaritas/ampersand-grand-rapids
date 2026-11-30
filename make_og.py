#!/usr/bin/env python3
"""Make public/og.png — deterministic 1200x630 share card for Ampersand (GR MI).
Lane make_og.py lineage: PIL draws the real headline; geometry asserts
guarantee the headline fits and no line crosses the bottom margin; the
ink-ratio guard blocks an under-filled card. Georgia serif per site design.
Run: python3 make_og.py  -> public/og.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
INK_DEEP = (20, 27, 38)      # #141b26
INK_END = (38, 48, 63)       # #26303f
PLATE = (47, 141, 116)       # #2f8d74
GOLD = (185, 137, 47)        # #b9892f
CREAM = (247, 242, 231)      # #f7f2e7
MIST = (231, 226, 211)

SERIF = ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
         "/System/Library/Fonts/Supplemental/Georgia.ttf",
         "/System/Library/Fonts/Helvetica.ttc"]
SERIF_IT = ["/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf",
            "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"] + SERIF
SANS = ["/System/Library/Fonts/SFNSDisplay.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"]

def load(paths, size, italic=False):
    ps = (SERIF_IT if italic else []) + list(paths)
    for p in ps:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), INK_DEEP)
d = ImageDraw.Draw(img)

# ink-deep gradient (matches the site hero direction feel: top-left darkest)
def grad(y):
    t = y / H
    return tuple(int(INK_DEEP[i] + (INK_END[i] - INK_DEEP[i]) * t) for i in range(3))
for y in range(H):
    d.line([(0, y), (W, y)], fill=grad(y))

# giant watermark ampersand, right side, low-alpha viridian
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
f_wm = load(SERIF, 400, italic=True)
od.text((W - 340, -60), "&", font=f_wm, fill=PLATE + (42,))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

# top gold rule + bottom bands
d.rectangle([0, 0, W, 6], fill=GOLD)
d.rectangle([0, H - 64, W, H - 6], fill=PLATE)
d.rectangle([0, H - 6, W, H], fill=GOLD)

MARGIN = 72

def fit(font_size, text, max_w, serif=True, italic=False):
    f = load(SERIF if serif else SANS, font_size, italic=italic) if serif else load(SANS, font_size)
    bbox = d.textbbox((0, 0), text, font=f)
    return bbox[2] - bbox[0] <= max_w

# kicker
kicker = "NEW ON FULTON STREET · GRAND RAPIDS, MI"
f_kick = load(SANS, 24)
kb = d.textbbox((0, 0), kicker, font=f_kick)
assert (kb[2] - kb[0]) <= W - 2 * MARGIN, "kicker too wide"
y = 78
d.text((MARGIN, y), kicker, font=f_kick, fill=GOLD)
y += (kb[3] - kb[1]) + 34

# headline "Ampersand" with viridian italic ampersand prefix
head = "Ampersand"
size = 130
while size > 40 and not fit(size, "& " + head, W - 2 * MARGIN):
    size -= 4
f_head = load(SERIF, size)
ab = d.textbbox((0, 0), "&", font=f_head)
aw = ab[2] - ab[0]
hb = d.textbbox((0, 0), head, font=f_head)
hw, hh = hb[2] - hb[0], hb[3] - hb[1]
assert aw + 8 + hw <= W - 2 * MARGIN, f"headline too wide {aw + 8 + hw}"
d.text((MARGIN, y), "&", font=f_head, fill=PLATE)
d.text((MARGIN + aw + 8, y), head, font=f_head, fill=CREAM)
y += hh + 24

# tagline (serif italic)
tagline = "Pens, planners & a working 1922 press."
size2 = 46
while size2 > 26 and not fit(size2, tagline, W - 2 * MARGIN, serif=True, italic=True):
    size2 -= 2
f_tag = load(SERIF, size2, italic=True)
tb = d.textbbox((0, 0), tagline, font=f_tag)
d.text((MARGIN, y), tagline, font=f_tag, fill=MIST)
y += (tb[3] - tb[1]) + 44

# press plate motif: gold double rule + ink rectangle (letterpress plate mark)
py0 = y + 6
d.rectangle([MARGIN, py0, MARGIN + 300, py0 + 4], fill=GOLD)
d.rectangle([MARGIN, py0 + 10, MARGIN + 300, py0 + 14], fill=GOLD)
d.rectangle([MARGIN, py0 + 26, MARGIN + 210, py0 + 62], fill=(30, 42, 54))
d.rectangle([MARGIN + 8, py0 + 34, MARGIN + 150, py0 + 40], fill=(90, 110, 130))
d.rectangle([MARGIN + 8, py0 + 46, MARGIN + 120, py0 + 52], fill=(90, 110, 130))

meta = "Opened Saturday, November 28, 2026 · 943 Fulton Street East"
f_met = load(SANS, 26)
mb = d.textbbox((0, 0), meta, font=f_met)
assert (mb[2] - mb[0]) <= W - 2 * MARGIN, "meta line too wide"
d.text((MARGIN, py0 + 92), meta, font=f_met, fill=CREAM)
max_ink_y = py0 + 92 + (mb[3] - mb[1])

band_txt = "hello@papillonstationery.com"
f_bnd = load(SANS, 21)
bb = d.textbbox((0, 0), band_txt, font=f_bnd)
assert (bb[2] - bb[0]) <= W - 2 * MARGIN, "band line too wide"
d.text(((W - (bb[2] - bb[0])) // 2, H - 47), band_txt, font=f_bnd, fill=(240, 250, 246))
max_ink_y = max(max_ink_y, H - 47 + (bb[3] - bb[1]))
assert max_ink_y <= H - 8, f"ink crosses bottom margin: {max_ink_y}"

# ink-ratio guard: colored (non-background) pixel ratio vs the row gradient
dark = 0
px = img.load()
for yy in range(0, H, 3):
    gcol = grad(yy)
    for xx in range(0, W, 3):
        r, gg, b = px[xx, yy][:3]
        if max(abs(r - gcol[0]), abs(gg - gcol[1]), abs(b - gcol[2])) > 14:
            dark += 1
ratio = dark / ((H // 3 + 1) * (W // 3 + 1))
assert ratio > 0.12, f"card under-filled, ink ratio {ratio:.3f}"

img.save(OUT, "PNG", optimize=True)
print("OG OK", OUT, os.path.getsize(OUT), "bytes, ink ratio", round(ratio, 3))
