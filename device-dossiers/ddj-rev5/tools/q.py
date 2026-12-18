"""Query the page-7 drawing in mm: list paths inside a box, optionally save a zoomed crop with a 5 mm grid.
usage: python3 -I q.py <p7.json> <pdf> x0 y0 x1 y1 [minsize_mm] [--png out.png] [--zoom px_per_mm]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
a = sys.argv[1:]; js, pdf = a[0], a[1]; xa, ya, xb, yb = map(float, a[2:6]); mins = float(a[6]) if len(a) > 6 and not a[6].startswith('--') else 1.0
P = load(js); seen = set()
for p in sorted(P, key=lambda p: (round(p['cy'], 0), p['cx'])):
    if p['mx0'] >= xa - 0.01 and p['mx1'] <= xb + 0.01 and p['my0'] >= ya - 0.01 and p['my1'] <= yb + 0.01 and (p['mw'] >= mins or p['mh'] >= mins):
        k = (round(p['mx0'], 1), round(p['my0'], 1), round(p['mw'], 1), round(p['mh'], 1))
        if k in seen: continue
        seen.add(k)
        print('c %7.2f %7.2f  wh %6.2f %6.2f  box %7.2f %7.2f %7.2f %7.2f  %-14s F%s S%s w%s' % (p['cx'], p['cy'], p['mw'], p['mh'], p['mx0'], p['my0'], p['mx1'], p['my1'], p['types'][:14], g(p['fill']), g(p['color']), p['width']))
if '--png' in a:
    import pymupdf as fitz
    from PIL import Image, ImageDraw
    out = a[a.index('--png') + 1]; zpm = float(a[a.index('--zoom') + 1]) if '--zoom' in a else 20.0
    doc = fitz.open(pdf); pg = doc[6]
    clip = fitz.Rect(X0 + xa / S, Y0 + ya / S, X0 + xb / S, Y0 + yb / S); zoom = zpm * S
    pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip); pix.save(out)
    im = Image.open(out).convert('RGB'); dr = ImageDraw.Draw(im); k = im.width / (xb - xa)
    for v in range(int(math.ceil(xa / 5)) * 5, int(xb) + 1, 5): x = (v - xa) * k; dr.line([(x, 0), (x, im.height)], fill=(0, 160, 255) if v % 10 else (0, 90, 255), width=1); dr.text((x + 2, 2), str(v), fill=(0, 0, 255))
    for v in range(int(math.ceil(ya / 5)) * 5, int(yb) + 1, 5): y = (v - ya) * k; dr.line([(0, y), (im.width, y)], fill=(0, 160, 255) if v % 10 else (0, 90, 255), width=1); dr.text((2, y + 2), str(v), fill=(0, 0, 255))
    im.save(out); print('png', out, im.size)
