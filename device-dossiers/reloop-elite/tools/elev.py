"""Render a region of the front or rear elevation (manual p.15) with a mm grid in unit coordinates
(front: x from the unit's left as seen from the front; rear: x_rear_view from the viewer's left), z up from the desk.
The elevations are drawn at the top drawing's scale (0.62041 mm/pt), centred on the unit centre.
usage: python3 -I tools/elev.py <front|rear> x0 z0 x1 z1 <out.png> [px_per_mm=12] [grid=5]"""
import sys, os, math
import pymupdf as fitz
from PIL import Image, ImageDraw
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
which = sys.argv[1]; x0, z0, x1, z1 = map(float, sys.argv[2:6]); out = sys.argv[6]
ppm = float(sys.argv[7]) if len(sys.argv) > 7 else 12.0; grid = float(sys.argv[8]) if len(sys.argv) > 8 else 5.0
K = 290.0 / 467.433; XM = (61.671 + 519.432) / 2
ob = 239.56 if which == 'front' else 451.03
ox = XM - 145 / K
pg = fitz.open(os.path.join(DEV, 'raw/manuals/reloop_elite_238128_IM.pdf'))[14]
clip = fitz.Rect(ox + x0 / K, ob - z1 / K, ox + x1 / K, ob - z0 / K)
pix = pg.get_pixmap(matrix=fitz.Matrix(ppm * K, ppm * K), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
g = math.ceil(x0 / grid) * grid
while g <= x1:
    px = (g - x0) * im.width / (x1 - x0); dr.line([(px, 0), (px, im.height)], fill=(0, 170, 255) if g % (grid * 2) else (255, 60, 60)); dr.text((px + 2, 2), '%g' % g, fill=(0, 90, 255)); g += grid
g = math.ceil(z0 / grid) * grid
while g <= z1:
    py = (z1 - g) * im.height / (z1 - z0); dr.line([(0, py), (im.width, py)], fill=(0, 170, 255) if g % (grid * 2) else (255, 60, 60)); dr.text((2, py + 2), '%g' % g, fill=(0, 90, 255)); g += grid
im.save(out); print(out, im.size)
