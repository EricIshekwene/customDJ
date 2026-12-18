"""Render a region of the top drawing (p.8) with a mm grid in top-panel coordinates.
usage: python3 -I tools/gridcrop.py x0 y0 x1 y1 <out.png> [px_per_mm=10] [grid=5]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import X0, Y0, K, DEV
import pymupdf as fitz
from PIL import Image, ImageDraw
x0, y0, x1, y1 = map(float, sys.argv[1:5]); out = sys.argv[5]
ppm = float(sys.argv[6]) if len(sys.argv) > 6 else 10.0; grid = float(sys.argv[7]) if len(sys.argv) > 7 else 5.0
pg = fitz.open(os.path.join(DEV, 'raw/manuals/DJM_S5_DRI1776A_manual.pdf'))[7]
clip = fitz.Rect(X0 + x0 / K, Y0 + y0 / K, X0 + x1 / K, Y0 + y1 / K)
pix = pg.get_pixmap(matrix=fitz.Matrix(ppm * K, ppm * K), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
g = math.ceil(x0 / grid) * grid
while g <= x1:
    px = (g - x0) * ppm; dr.line([(px, 0), (px, im.height)], fill=(0, 170, 255) if g % (grid * 2) else (0, 90, 255)); dr.text((px + 2, 2), '%g' % g, fill=(0, 60, 255)); g += grid
g = math.ceil(y0 / grid) * grid
while g <= y1:
    py = (g - y0) * ppm; dr.line([(0, py), (im.width, py)], fill=(0, 170, 255) if g % (grid * 2) else (0, 90, 255)); dr.text((2, py + 2), '%g' % g, fill=(0, 60, 255)); g += grid
im.save(out); print(out, im.size)
