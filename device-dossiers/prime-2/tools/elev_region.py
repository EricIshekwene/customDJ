"""Render part of the page-17 front or rear elevation with a mm grid (x from the drawing's left edge, z up from the desk).

usage: python3 -I tools/elev_region.py <guide pdf> front|rear <x0_mm> <z0_mm> <x1_mm> <z1_mm> <out.png> [px_per_mm=8] [grid=5]
Scale: both elevations are 468.62 pt wide = published 644.8 mm, so 1.375957 mm/pt (round sockets measure 0.999 high/wide,
so the vertical scale is the same). Front: left edge pt 63.331, desk (foot pads) pt y 172.39. Rear: left edge pt 63.33,
desk pt y 410.976. On the rear view the drawing's left edge is the unit's right end (x_rear_view)."""
import sys, math
import pymupdf as fitz
from PIL import Image, ImageDraw
pdf, which = sys.argv[1], sys.argv[2]; x0, z0, x1, z1 = map(float, sys.argv[3:7]); out = sys.argv[7]
S = float(sys.argv[8]) if len(sys.argv) > 8 else 8.0; g = float(sys.argv[9]) if len(sys.argv) > 9 else 5.0
K = 644.8 / 468.62; X0, ZD = (63.331, 172.39) if which == 'front' else (63.33, 410.976)
pg = fitz.open(pdf)[16]
clip = fitz.Rect(X0 + x0 / K, ZD - z1 / K, X0 + x1 / K, ZD - z0 / K)
pix = pg.get_pixmap(matrix=fitz.Matrix(S * K, S * K), clip=clip, alpha=False)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im, 'RGBA')
v = math.ceil(x0 / g) * g
while v <= x1: X = (v - x0) * S; dr.line([(X, 0), (X, im.height)], fill=(0, 140, 255, 70 if v % (2 * g) else 140)); dr.text((X + 2, 2), f'{v:g}', fill=(0, 90, 255, 255)); v += g
v = math.ceil(z0 / g) * g
while v <= z1: Y = (z1 - v) * S; dr.line([(0, Y), (im.width, Y)], fill=(0, 140, 255, 70 if v % (2 * g) else 140)); dr.text((2, Y + 2), f'{v:g}', fill=(0, 90, 255, 255)); v += g
im.save(out); print(out, im.size)
