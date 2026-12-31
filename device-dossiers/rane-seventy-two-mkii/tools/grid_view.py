"""Render a region of a manual page (or an image scaled by px/mm) with a 10 mm grid, for reading positions.
usage: python3 -I grid_view.py page <pdf> <page> <out.png> <x0_mm> <y0_mm> <x1_mm> <y1_mm> [px_per_mm]
Panel mm use the p.4 scale (tools/p4_shapes.py)."""
import sys
import pymupdf
from PIL import Image, ImageDraw
OX, OY = 42.312, 90.035
K = 285.0 / (353.029 - 42.312)
a = sys.argv[1:]
pdf, page, out = a[1], int(a[2]), a[3]
x0, y0, x1, y1 = map(float, a[4:8]); ppm = float(a[8]) if len(a) > 8 else 8.0
doc = pymupdf.open(pdf); pg = doc[page - 1]
zoom = ppm * K  # px per pt
clip = pymupdf.Rect(OX + x0 / K, OY + y0 / K, OX + x1 / K, OY + y1 / K)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im)
import math
for gx in range(int(math.ceil(x0 / 10) * 10), int(x1) + 1, 10):
    X = (gx - x0) * ppm; dr.line([(X, 0), (X, im.height)], fill=(255, 0, 0) if gx % 50 == 0 else (255, 150, 150), width=1)
    dr.text((X + 2, 2), str(gx), fill=(200, 0, 0))
for gy in range(int(math.ceil(y0 / 10) * 10), int(y1) + 1, 10):
    Y = (gy - y0) * ppm; dr.line([(0, Y), (im.width, Y)], fill=(0, 0, 255) if gy % 50 == 0 else (150, 150, 255), width=1)
    dr.text((2, Y + 2), str(gy), fill=(0, 0, 200))
im.save(out); print(out, im.size)
