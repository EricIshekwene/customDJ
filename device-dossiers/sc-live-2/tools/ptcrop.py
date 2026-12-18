"""Render a region of the guide's page-28 top drawing in PDF points with a labelled 1-pt / 5-pt grid (reading by eye).

usage: python3 -I ptcrop.py <pdf> <x0_pt> <y0_pt> <x1_pt> <y1_pt> <out.png> [px_per_pt=20] [page=28]"""
import sys, math
import pymupdf as fitz
from PIL import Image, ImageDraw
pdf, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
S = float(sys.argv[7]) if len(sys.argv) > 7 else 20.0
pg = fitz.open(pdf)[int(sys.argv[8]) - 1 if len(sys.argv) > 8 else 27]
pix = pg.get_pixmap(matrix=fitz.Matrix(S, S), clip=fitz.Rect(x0, y0, x1, y1))
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im, 'RGBA')
step = 1 if (x1 - x0) < 40 else 5
for gx in range(int(math.ceil(x0 / step)) * step, int(x1) + 1, step):
    a = (gx - x0) * S; dr.line([(a, 0), (a, im.height)], fill=(0, 120, 255, 70 if gx % 5 else 150), width=1)
    if gx % 5 == 0: dr.text((a + 2, 2), str(gx), fill=(0, 90, 255, 255))
for gy in range(int(math.ceil(y0 / step)) * step, int(y1) + 1, step):
    a = (gy - y0) * S; dr.line([(0, a), (im.width, a)], fill=(0, 120, 255, 70 if gy % 5 else 150), width=1)
    if gy % 5 == 0: dr.text((2, a + 2), str(gy), fill=(0, 90, 255, 255))
im.save(out); print(out, im.size)
