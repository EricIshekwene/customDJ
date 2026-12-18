"""Render a side view of the manual page-3 drawing with a (y, z) mm grid.

usage: python3 -I tools/side_grid.py <pdf> <page> right|left <out.png> [px_per_mm=10]
right view: rear on the right (y = (508.22 - x_pt) * S); left view: rear on the left (y = (x_pt - 61.52) * S).
z = (desk_pt - y_pt) * S, desk = feet bottom (right 469.39 pt, left 575.493 pt). S = 220 / 315.629.
"""
import sys, math
import pymupdf as fitz
from PIL import Image, ImageDraw
S = 220.0 / 315.629
pdf, page, side, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
ppm = float(sys.argv[5]) if len(sys.argv) > 5 else 10.0
if side == 'right': XR, DESK = 508.22, 469.39; xa, xb = XR - 232 / S, XR + 14 / S
else: XL, DESK = 61.52, 575.493; xa, xb = XL - 6 / S, XL + 232 / S
ya, yb = DESK - 62 / S, DESK + 3 / S
doc = fitz.open(pdf); pg = doc[page - 1]; zoom = ppm * S
pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(xa, ya, xb, yb))
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
def px_of_y(y):  # unit y -> image x
    xp = (XR - y / S) if side == 'right' else (XL + y / S)
    return (xp - xa) * zoom
def py_of_z(z): return (DESK - z / S - ya) * zoom
for y in range(-10, 240, 5):
    p = px_of_y(y); c = (255, 0, 0) if y % 10 == 0 else (255, 170, 170)
    dr.line([(p, 0), (p, im.height)], fill=c); (y % 10 == 0) and dr.text((p + 2, 2), str(y), fill=(200, 0, 0))
for z in range(0, 62, 2):
    p = py_of_z(z); c = (0, 0, 255) if z % 10 == 0 else (170, 170, 255)
    dr.line([(0, p), (im.width, p)], fill=c); (z % 10 == 0) and dr.text((2, p - 12), str(z), fill=(0, 0, 200))
im.save(out); print(out, im.size)
