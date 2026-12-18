"""Render a region of the manual page-3 drawing (in top-panel mm) with a mm grid, for reading parts by eye.

usage: python3 -I tools/crop_grid.py <pdf> <page> x0 x1 y0 y1 <out.png> [px_per_mm=12] [grid=5]
"""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw
X0, Y0 = 57.452, 53.663
S = 220.0 / 315.629
pdf, page = sys.argv[1], int(sys.argv[2])
xa, xb, ya, yb = map(float, sys.argv[3:7]); out = sys.argv[7]
ppm = float(sys.argv[8]) if len(sys.argv) > 8 else 12.0
g = float(sys.argv[9]) if len(sys.argv) > 9 else 5.0
doc = fitz.open(pdf); pg = doc[page - 1]
zoom = ppm * S  # px per pt
clip = fitz.Rect(X0 + xa / S, Y0 + ya / S, X0 + xb / S, Y0 + yb / S)
pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im)
import math
x = math.ceil(xa / g) * g
while x <= xb:
    px = (x - xa) * ppm; c = (255, 0, 0) if abs(x % (g * 2)) < 1e-6 else (255, 150, 150)
    dr.line([(px, 0), (px, im.height)], fill=c, width=1); dr.text((px + 2, 2), f'{x:g}', fill=(200, 0, 0)); x += g
y = math.ceil(ya / g) * g
while y <= yb:
    py = (y - ya) * ppm; c = (0, 0, 255) if abs(y % (g * 2)) < 1e-6 else (150, 150, 255)
    dr.line([(0, py), (im.width, py)], fill=c, width=1); dr.text((2, py + 2), f'{y:g}', fill=(0, 0, 200)); y += g
im.save(out); print(out, im.size)
