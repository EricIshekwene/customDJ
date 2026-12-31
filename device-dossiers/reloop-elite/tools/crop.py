"""Render a region of the p.14 top drawing with a mm grid (x right from the rear-left corner, y toward the DJ).
usage: python3 -I tools/crop.py x0 y0 x1 y1 <out.png> [px_per_mm=10] [grid=5] [page=14]
Scale: top-face outline 467.433 pt wide = 290 mm (published width)."""
import sys, os, math
import pymupdf as fitz
from PIL import Image, ImageDraw
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
x0, y0, x1, y1 = map(float, sys.argv[1:5]); out = sys.argv[5]
ppm = float(sys.argv[6]) if len(sys.argv) > 6 else 10.0; grid = float(sys.argv[7]) if len(sys.argv) > 7 else 5.0
page = int(sys.argv[8]) if len(sys.argv) > 8 else 14
OX, OY, K = 71.007, 101.828, 290.0 / 467.433
pg = fitz.open(os.path.join(DEV, 'raw/manuals/reloop_elite_238128_IM.pdf'))[page - 1]
clip = fitz.Rect(OX + x0 / K, OY + y0 / K, OX + x1 / K, OY + y1 / K)
pix = pg.get_pixmap(matrix=fitz.Matrix(ppm * K, ppm * K), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
g = math.ceil(x0 / grid) * grid
while g <= x1:
    px = (g - x0) * im.width / (x1 - x0); dr.line([(px, 0), (px, im.height)], fill=(0, 170, 255) if g % (grid * 2) else (255, 60, 60)); dr.text((px + 2, 2), '%g' % g, fill=(0, 90, 255)); g += grid
g = math.ceil(y0 / grid) * grid
while g <= y1:
    py = (g - y0) * im.height / (y1 - y0); dr.line([(0, py), (im.width, py)], fill=(0, 170, 255) if g % (grid * 2) else (255, 60, 60)); dr.text((2, py + 2), '%g' % g, fill=(0, 90, 255)); g += grid
im.save(out); print(out, im.size)
