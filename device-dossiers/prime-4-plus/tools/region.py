"""Render a region of the page-6 drawing (bubbles removed) in panel mm with a labelled 10 mm grid, for reading by eye.

usage: python3 -I region.py <pdf> <x0_mm> <y0_mm> <x1_mm> <y1_mm> <out.png> [px_per_mm=12] [shapes.json]
The non-uniform page scale (KX, KY, see vec_shapes.py) is undone, so the image is true to panel mm.
With shapes.json, circle centres are marked red and rectangle outlines blue."""
import sys, json, math
import pymupdf as fitz
from PIL import Image, ImageDraw
KX = 728.47 / (529.834 - 64.729); KY = KX * 1.0161; X0, Y0 = 64.729, 212.153
pdf, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
S = float(sys.argv[7]) if len(sys.argv) > 7 else 12.0
src = fitz.open(pdf)[5]
dd = fitz.open(); dst = dd.new_page(width=src.rect.width, height=src.rect.height); sh = dst.new_shape()
for dr in src.get_drawings():
    r = dr['rect']; f = dr.get('fill'); c = dr.get('color')
    if f and abs(f[0] - 0.137) < 0.004 and abs(r.width - r.height) < 0.6 and 12 < r.width < 15.5: continue
    if c and c[0] == 1.0 and c[1] == 1.0 and abs(r.width - r.height) < 0.6 and 12 < r.width < 15.5: continue
    for it in dr['items']:
        if it[0] == 'l': sh.draw_line(it[1], it[2])
        elif it[0] == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif it[0] == 're': sh.draw_rect(it[1])
        elif it[0] == 'qu': sh.draw_quad(it[1])
    sh.finish(color=c, fill=f, width=dr.get('width') or 0.1, closePath=dr.get('closePath', False), even_odd=dr.get('even_odd', False))
sh.commit()
clip = fitz.Rect(X0 + x0 / KX, Y0 + y0 / KY, X0 + x1 / KX, Y0 + y1 / KY)
pix = dst.get_pixmap(matrix=fitz.Matrix(S * KX, S * KY), clip=clip, alpha=False)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); dr = ImageDraw.Draw(im, 'RGBA')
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
