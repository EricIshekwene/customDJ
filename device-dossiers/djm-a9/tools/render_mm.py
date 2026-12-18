"""Render a region of a PDF page so that 1 mm on the unit = <ppm> px, with an optional 10 mm grid (private viewing aid).
usage: python3 -I tools/render_mm.py <pdf> <page> <x0_pt> <y0_pt> <mm_per_pt> <ppm> <out.png> [--clip x0,y0,x1,y1 (mm)] [--grid]
The origin (x0_pt, y0_pt) maps to 0,0 mm."""
import sys, pymupdf as fitz
from PIL import Image, ImageDraw
a = sys.argv[1:]; pdf, page, x0, y0, k, ppm, out = a[0], int(a[1]), float(a[2]), float(a[3]), float(a[4]), float(a[5]), a[6]
clip = list(map(float, a[a.index('--clip') + 1].split(','))) if '--clip' in a else None
pg = fitz.open(pdf)[page - 1]; z = k * ppm  # px per pt
if clip: r = fitz.Rect(x0 + clip[0] / k, y0 + clip[1] / k, x0 + clip[2] / k, y0 + clip[3] / k)
else: r = pg.rect; clip = [(r.x0 - x0) * k, (r.y0 - y0) * k, (r.x1 - x0) * k, (r.y1 - y0) * k]
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=r, alpha=False); pix.save(out)
if '--grid' in a:
    im = Image.open(out).convert('RGB'); dr = ImageDraw.Draw(im)
    import math
    for gx in range(int(math.ceil(clip[0] / 10)) * 10, int(clip[2]) + 1, 10):
        X = (gx - clip[0]) * ppm; dr.line([(X, 0), (X, im.height)], fill=(0, 160, 255) if gx % 50 else (255, 0, 160), width=1); dr.text((X + 2, 2), str(gx), fill=(0, 90, 200))
    for gy in range(int(math.ceil(clip[1] / 10)) * 10, int(clip[3]) + 1, 10):
        Y = (gy - clip[1]) * ppm; dr.line([(0, Y), (im.width, Y)], fill=(0, 160, 255) if gy % 50 else (255, 0, 160), width=1); dr.text((2, Y + 2), str(gy), fill=(0, 90, 200))
    im.save(out)
print(out, pix.width, pix.height)
