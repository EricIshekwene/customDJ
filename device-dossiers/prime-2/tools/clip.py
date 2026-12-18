"""Render a clip of a manual page (pt coordinates) at a given zoom, for reading by eye.
usage: python3 -I tools/clip.py <pdf> <page 1-based> <x0> <y0> <x1> <y1> <out.png> [zoom=8] [grid_pt]
With grid_pt, draws a light grid every grid_pt points labelled in pt."""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw
pdf, page = sys.argv[1], int(sys.argv[2]); x0, y0, x1, y1 = map(float, sys.argv[3:7]); out = sys.argv[7]
z = float(sys.argv[8]) if len(sys.argv) > 8 else 8.0
pg = fitz.open(pdf)[page - 1]
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(x0, y0, x1, y1), alpha=False)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
if len(sys.argv) > 9:
    g = float(sys.argv[9]); dr = ImageDraw.Draw(im, 'RGBA'); import math
    v = math.ceil(x0 / g) * g
    while v <= x1: X = (v - x0) * z; dr.line([(X, 0), (X, im.height)], fill=(0, 140, 255, 90)); dr.text((X + 2, 2), f'{v:g}', fill=(0, 90, 255, 255)); v += g
    v = math.ceil(y0 / g) * g
    while v <= y1: Y = (v - y0) * z; dr.line([(0, Y), (im.width, Y)], fill=(0, 140, 255, 90)); dr.text((2, Y + 2), f'{v:g}', fill=(0, 90, 255, 255)); v += g
im.save(out); print(out, im.size)
