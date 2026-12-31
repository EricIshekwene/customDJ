"""Render a region of an elevation view (front / rear / side) of the W&D drawing with a 5 mm grid.
usage: python3 -I tools/wd_render_view.py <view> u0 z0 u1 z1 out.png [px_per_mm]
view: front (u from the left end, z up from the desk), side (right end view: u from the FRONT edge of the body, z up),
      rear (u = unit x as on top, drawing is upside down: z measured from the desk down the page)"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
import pymupdf
from PIL import Image, ImageDraw
V = {'front': (187.56, 692.24, 1, -1), 'side': (None, 692.24, 1, -1), 'rear': (187.56, None, 1, 1)}
a = sys.argv[1:]; view = a[0]; u0, z0, u1, z1 = map(float, a[1:5]); out = a[5]; ppm = float(a[6]) if len(a) > 6 else 10
import json
cfg = json.load(open(os.path.join(ROOT, 'work', 'views.json')))[view]
ox, oz, su, sz = cfg['ox'], cfg['oz'], cfg['su'], cfg['sz']
doc = pymupdf.open(os.path.join(ROOT, 'raw/manuals/XONE_96-WEIGHTS-AND-DIMS.pdf')); pg = doc[0]
# page pt of a (u, z) point
P = lambda u, z: (ox + su * u / K, oz + sz * z / K)
xa, ya = P(u0, z0); xb, yb = P(u1, z1)
clip = pymupdf.Rect(min(xa, xb), min(ya, yb), max(xa, xb), max(ya, yb)); zoom = ppm * K
pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im)
def px(u, z): x, y = P(u, z); return ((x - clip.x0) * zoom, (y - clip.y0) * zoom)
for gu in range(int(math.ceil(min(u0, u1) / 5)) * 5, int(max(u0, u1)) + 1, 5):
    X = px(gu, 0)[0]; dr.line([(X, 0), (X, im.height)], fill=(255, 0, 0) if gu % 50 == 0 else (255, 170, 170)); dr.text((X + 2, 2), str(gu), fill=(255, 0, 0))
for gz in range(int(math.ceil(min(z0, z1) / 5)) * 5, int(max(z0, z1)) + 1, 5):
    Y = px(0, gz)[1]; dr.line([(0, Y), (im.width, Y)], fill=(0, 0, 255) if gz % 50 == 0 else (170, 170, 255)); dr.text((2, Y + 2), str(gz), fill=(0, 0, 255))
im.save(out); print(out, im.size)
