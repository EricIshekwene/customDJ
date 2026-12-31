"""Render a region of a manual page (given in top-panel mm) with a mm grid, for reading legends and checking positions.
usage: python3 -I tools/gridcrop.py <page> x0 y0 x1 y1 <out.png> [px_per_mm=12] [grid_mm=10]
Uses the p.10 top-panel frame from meas.py (origin rear-left of the top face)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
import pymupdf as fitz
from PIL import Image, ImageDraw
pg_no = int(sys.argv[1]); x0, y0, x1, y1 = map(float, sys.argv[2:6]); out = sys.argv[6]
ppm = float(sys.argv[7]) if len(sys.argv) > 7 else 12.0; grid = float(sys.argv[8]) if len(sys.argv) > 8 else 10.0
pdf = os.path.join(DEV, 'raw/manuals/DJM_S11_DRI1653B_manual_EN.pdf')
pg = fitz.open(pdf)[pg_no - 1]
clip = fitz.Rect(X0 + x0 / K, Y0 + y0 / K, X0 + x1 / K, Y0 + y1 / K)
dpi = ppm * K * 72 / 1.0  # px per pt = ppm*K -> dpi = 72*ppm*K
pix = pg.get_pixmap(matrix=fitz.Matrix(ppm * K, ppm * K), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im)
import math
g = math.ceil(x0 / grid) * grid
while g <= x1:
    px = (g - x0) * im.width / (x1 - x0); dr.line([(px, 0), (px, im.height)], fill=(0, 160, 255), width=1); dr.text((px + 2, 2), '%g' % g, fill=(0, 90, 255)); g += grid
g = math.ceil(y0 / grid) * grid
while g <= y1:
    py = (g - y0) * im.height / (y1 - y0); dr.line([(0, py), (im.width, py)], fill=(0, 160, 255), width=1); dr.text((2, py + 2), '%g' % g, fill=(0, 90, 255)); g += grid
im.save(out); print(out, im.size)
