"""Download the OFL font and draw the module's icon and banner.

Run from anywhere: python tools/make_assets.py
Only needs Pillow and internet access the first time.

If you want the official club crest as the icon, drop a PNG at
../assets/escudo.png before running. It will be resized to 512x512.
"""
from pathlib import Path
from urllib.request import urlretrieve

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "module"
(MODULE / "fonts").mkdir(parents=True, exist_ok=True)
(MODULE / "images").mkdir(parents=True, exist_ok=True)

# Barlow Condensed: a free OFL grotesque close to the sporty look of
# Boca's proprietary typeface (Fixture / CABJ 1905, both commercial).
BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/barlowcondensed/"
for name in ("BarlowCondensed-Regular.ttf", "BarlowCondensed-Bold.ttf", "OFL.txt"):
    dest = MODULE / "fonts" / name
    if not dest.exists():
        urlretrieve(BASE + name, dest)

regular = MODULE / "fonts" / "BarlowCondensed-Regular.ttf"
bold = MODULE / "fonts" / "BarlowCondensed-Bold.ttf"

# Icon: an original fan badge, NOT a copy of the official crest.
# To use the real crest, put your own PNG in ../assets/escudo.png.
S = 512
crest = ROOT / "assets" / "escudo.png"
if crest.exists():
    with Image.open(crest) as src:
        icon = src.convert("RGBA").resize((S, S), Image.Resampling.LANCZOS)
else:
    icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(icon)
    shield = [(256, 24), (472, 92), (472, 300), (256, 486), (40, 300), (40, 92)]
    d.polygon(shield, fill="#0B1F3C", outline="#F3B229", width=10)
    d.polygon([(256, 52), (444, 108), (444, 290), (256, 452), (68, 290), (68, 108)],
              outline="#4A86E8", width=6)
    d.rectangle((56, 214, 456, 298), fill="#F3B229")
    font = ImageFont.truetype(str(bold), 170)
    d.text((256, 256), "X", font=font, fill="#0B1F3C", anchor="mm")
icon.convert("RGB").save(MODULE / "images" / "icon.png", optimize=True)

# Banner: two blues + the traditional gold band, with the module name.
W, H = 1200, 600
banner = Image.new("RGB", (W, H))
px = banner.load()
top, bottom = (7, 19, 48), (16, 63, 121)
for y in range(H):
    t = y / (H - 1)
    c = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    for x in range(W):
        px[x, y] = c
d = ImageDraw.Draw(banner)
d.rectangle((0, 250, W, 332), fill="#F3B229")
d.rectangle((0, 236, W, 246), fill="#4A86E8")
d.rectangle((0, 336, W, 346), fill="#4A86E8")
title = ImageFont.truetype(str(bold), 108)
sub = ImageFont.truetype(str(regular), 40)
d.text((60, 398), "XENEIZE OS", font=title, fill="#F3B229")
d.text((64, 532), "azul y oro  ·  Mochy Music", font=sub, fill="#E8F0FF")
banner.save(MODULE / "images" / "banner.png", optimize=True)

print("assets ready")
