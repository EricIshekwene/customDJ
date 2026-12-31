"""Render a region of the front (p.9) or rear (p.10) elevation with a mm grid (x from the viewer's left, z up from the desk).
Scale from the outline path 4 (full width = published 245 mm); the desk is the bottom of path 4.
usage: python3 -I tools/elev.py <9|10> x0 z0 x1 z1 <out.png> [px_per_mm=12] [grid=5]"""
import sys, os, json, math
import pymupdf as fitz
from PIL import Image, ImageDraw
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pg_no = int(sys.argv[1]); x0, z0, x1, z1 = map(float, sys.argv[2:6]); out = sys.argv[6]
ppm = float(sys.argv[7]) if len(sys.argv) > 7 else 12.0; grid = float(sys.argv[8]) if len(sys.argv) > 8 else 5.0
v = json.load(open(os.path.join(DEV, 'work', 'v%d.json' % pg_no))); o = v['paths'][4]
k = 245.0 / o['w']; ox, ob = o['x0'], o['y1']
pg = fitz.open(os.path.join(DEV, 'raw/manuals/DJM_S5_DRI1776A_manual.pdf'))[pg_no - 1]
clip = fitz.Rect(ox + x0 / k, ob - z1 / k, ox + x1 / k, ob - z0 / k)
pix = pg.get_pixmap(matrix=fitz.Matrix(ppm * k, ppm * k), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
g = math.ceil(x0 / grid) * grid
while g <= x1:
    px = (g - x0) * im.width / (x1 - x0); dr.line([(px, 0), (px, im.height)], fill=(0, 170, 255) if g % (2*grid) else (0, 80, 255)); dr.text((px + 2, 2), '%g' % g, fill=(0, 60, 255)); g += grid
g = math.ceil(z0 / grid) * grid
while g <= z1:
    py = (z1 - g) * im.height / (z1 - z0); dr.line([(0, py), (im.width, py)], fill=(0, 170, 255) if g % (2*grid) else (0, 80, 255)); dr.text((2, py + 2), '%g' % g, fill=(0, 60, 255)); g += grid
im.save(out); print(out, im.size, 'scale', k)
