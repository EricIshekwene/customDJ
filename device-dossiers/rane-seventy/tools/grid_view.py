"""Render a region of the callout-free p.5 drawing (or any manual page) with a 10 mm grid in panel mm.
usage: python3 -I tools/grid_view.py <pdf> <page> <out.png> <x0_mm> <y0_mm> <x1_mm> <y1_mm> [px_per_mm]
Scale (p.5, SEVENTY guide v1.3): the body outline x 38.58..357.36 pt = published 285 mm -> 0.894033 mm/pt;
origin = outline rear-left corner (38.58, 91.14 pt)."""
import sys, math
import pymupdf
from PIL import Image, ImageDraw
OX, OY = 38.58, 91.14
K = 285.0 / (357.36 - 38.58)
a = sys.argv[1:]
pdf, page, out = a[0], int(a[1]), a[2]
x0, y0, x1, y1 = map(float, a[3:7]); ppm = float(a[7]) if len(a) > 7 else 8.0
doc = pymupdf.open(pdf); pg = doc[page - 1]
zoom = ppm * K
clip = pymupdf.Rect(OX + x0 / K, OY + y0 / K, OX + x1 / K, OY + y1 / K)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im)
for gx in range(int(math.ceil(x0 / 10) * 10), int(x1) + 1, 10):
    X = (gx - x0) * ppm; dr.line([(X, 0), (X, im.height)], fill=(255, 0, 0) if gx % 50 == 0 else (255, 160, 160), width=1)
    dr.text((X + 2, 2), str(gx), fill=(200, 0, 0))
for gy in range(int(math.ceil(y0 / 10) * 10), int(y1) + 1, 10):
    Y = (gy - y0) * ppm; dr.line([(0, Y), (im.width, Y)], fill=(0, 0, 255) if gy % 50 == 0 else (160, 160, 255), width=1)
    dr.text((2, Y + 2), str(gy), fill=(0, 0, 200))
im.save(out); print(out, im.size)
