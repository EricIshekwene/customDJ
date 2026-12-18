"""Render a region of the page-28 drawing in panel mm with a labelled 10 mm grid (reading controls by eye).

usage: python3 -I region.py <pdf> <x0_mm> <y0_mm> <x1_mm> <y1_mm> <out.png> [px_per_mm=12] [shapes.json]
With shapes.json, circle centres are marked red and rectangle outlines blue. Scale as in vec_shapes.py."""
import sys, json, math
import pymupdf as fitz
from PIL import Image, ImageDraw
SY = 391.2 / (410.22 - 106.50); SX = SY * 1.00566; X0, Y0 = 41.22, 150.78
pdf, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
S = float(sys.argv[7]) if len(sys.argv) > 7 else 12.0
pg = fitz.open(pdf)[27]
clip = fitz.Rect(X0 + x0 / SX, Y0 + y0 / SY, X0 + x1 / SX, Y0 + y1 / SY)
pix = pg.get_pixmap(matrix=fitz.Matrix(S * SX, 0, 0, S * SY, 0, 0), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im, 'RGBA')
P = lambda x, y: ((x - x0) * S, (y - y0) * S)
for gx in range(int(math.ceil(x0 / 10)) * 10, int(x1) + 1, 10):
    a = P(gx, y0); dr.line([a, (a[0], im.height)], fill=(0, 160, 255, 90) if gx % 50 else (0, 90, 255, 170), width=1); dr.text((a[0] + 2, 2), str(gx), fill=(0, 90, 255, 255))
for gy in range(int(math.ceil(y0 / 10)) * 10, int(y1) + 1, 10):
    a = P(x0, gy); dr.line([a, (im.width, a[1])], fill=(0, 160, 255, 90) if gy % 50 else (0, 90, 255, 170), width=1); dr.text((2, a[1] + 2), str(gy), fill=(0, 90, 255, 255))
if len(sys.argv) > 8:
    s = json.load(open(sys.argv[8]))
    for c in s['circles']:
        if x0 <= c['x'] <= x1 and y0 <= c['y'] <= y1: cx, cy = P(c['x'], c['y']); dr.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 0, 0, 200))
    for r in s['rects']:
        if x0 <= r['x'] <= x1 and y0 <= r['y'] <= y1 and r['w'] > 2 and r['d'] > 2:
            a = P(r['x'] - r['w'] / 2, r['y'] - r['d'] / 2); b = P(r['x'] + r['w'] / 2, r['y'] + r['d'] / 2); dr.rectangle([a, b], outline=(0, 0, 255, 120))
im.save(out); print(out, im.size)
