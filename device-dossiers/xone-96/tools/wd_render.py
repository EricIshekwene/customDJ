"""Render a region of the W&D drawing's top view with a 10 mm grid (mm coordinates of the top panel).
usage: python3 -I tools/wd_render.py x0 y0 x1 y1 out.png [px_per_mm]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
import pymupdf
from PIL import Image, ImageDraw
a = sys.argv[1:]; x0, y0, x1, y1 = map(float, a[:4]); out = a[4]; ppm = float(a[5]) if len(a) > 5 else 12
doc = pymupdf.open(os.path.join(ROOT, 'raw/manuals/XONE_96-WEIGHTS-AND-DIMS.pdf')); pg = doc[0]
zoom = ppm * K
clip = pymupdf.Rect(X0 + x0 / K, Y0 + y0 / K, X0 + x1 / K, Y0 + y1 / K)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im)
import math
for gx in range(int(math.ceil(x0 / 10)) * 10, int(x1) + 1, 10):
    X = (gx - x0) * ppm; dr.line([(X, 0), (X, im.height)], fill=(255, 150, 150) if gx % 50 else (255, 0, 0), width=1); dr.text((X + 2, 2), str(gx), fill=(255, 0, 0))
for gy in range(int(math.ceil(y0 / 10)) * 10, int(y1) + 1, 10):
    Y = (gy - y0) * ppm; dr.line([(0, Y), (im.width, Y)], fill=(150, 150, 255) if gy % 50 else (0, 0, 255), width=1); dr.text((2, Y + 2), str(gy), fill=(0, 0, 255))
im.save(out); print(out, im.size)
