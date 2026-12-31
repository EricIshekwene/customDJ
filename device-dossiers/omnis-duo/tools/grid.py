"""Render a region of a manual drawing page with a 10 mm grid in panel mm (for reading).
usage: python3 -I tools/grid.py <pdf> <page> <x0> <y0> <x1> <y1> <px_per_mm> <out.png> [K X0 Y0]
Defaults: cover p.1 scale (K = 500/419.545 mm/pt, origin 48.167, 128.287 pt)."""
import sys, pymupdf
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; pdf, page = a[0], int(a[1]); x0, y0, x1, y1, ppm = map(float, a[2:7]); out = a[7]
K, X0, Y0 = (float(a[8]), float(a[9]), float(a[10])) if len(a) > 10 else (500 / 419.545, 48.167, 128.287)
doc = pymupdf.open(pdf); pg = doc[page - 1]
clip = pymupdf.Rect(X0 + x0 / K, Y0 + y0 / K, X0 + x1 / K, Y0 + y1 / K)
dpi = ppm * K * 72
pix = pg.get_pixmap(dpi=int(round(dpi)), clip=clip); im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
s = pix.width / (x1 - x0); dr = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
except Exception: f = None
import math
for gx in range(int(math.ceil(x0 / 10) * 10), int(x1) + 1, 10):
    X = (gx - x0) * s; dr.line([(X, 0), (X, im.height)], fill=(0, 160, 255) if gx % 50 else (255, 0, 160), width=1); dr.text((X + 2, 2), str(gx), fill=(0, 100, 200), font=f)
for gy in range(int(math.ceil(y0 / 10) * 10), int(y1) + 1, 10):
    Y = (gy - y0) * s; dr.line([(0, Y), (im.width, Y)], fill=(0, 160, 255) if gy % 50 else (255, 0, 160), width=1); dr.text((2, Y + 2), str(gy), fill=(0, 100, 200), font=f)
im.save(out); print(out, im.size)
