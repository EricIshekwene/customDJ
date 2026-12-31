"""Render a region of the top-panel drawing (guide v5.4.0 p.11) with a mm grid, for reading controls by eye.

usage: python3 -I grid_crop.py <pdf> <x0_mm> <y0_mm> <x1_mm> <y1_mm> <out.png> [px_per_mm=14] [page=11]
Panel mm use the vec_shapes.py frame (K = 1.458105 mm/pt, origin pt 312.84, 173.94). Grid: 1 mm faint, 5 mm mid, 10 mm labelled.
"""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw

pdf, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
S = float(sys.argv[7]) if len(sys.argv) > 7 else 14.0
page = int(sys.argv[8]) if len(sys.argv) > 8 else 11
K = 319.5 / (531.96 - 312.84); OX, OY = 312.84, 173.94
pg = fitz.open(pdf)[page - 1]
clip = fitz.Rect(OX + x0 / K, OY + y0 / K, OX + x1 / K, OY + y1 / K)
mat = fitz.Matrix(S * K, S * K)
pix = pg.get_pixmap(matrix=mat, clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im, 'RGBA')
import math
for v in range(math.ceil(x0), int(x1) + 1):
    X = (v - x0) * S; c = (255, 0, 0, 150) if v % 10 == 0 else (0, 120, 255, 90) if v % 5 == 0 else (0, 160, 255, 35)
    dr.line([(X, 0), (X, im.height)], fill=c, width=1)
    if v % 10 == 0: dr.text((X + 2, 2), str(v), fill=(255, 0, 0, 255))
for v in range(math.ceil(y0), int(y1) + 1):
    Y = (v - y0) * S; c = (255, 0, 0, 150) if v % 10 == 0 else (0, 120, 255, 90) if v % 5 == 0 else (0, 160, 255, 35)
    dr.line([(0, Y), (im.width, Y)], fill=c, width=1)
    if v % 10 == 0: dr.text((2, Y + 2), str(v), fill=(255, 0, 0, 255))
im.save(out); print(out, im.size)
