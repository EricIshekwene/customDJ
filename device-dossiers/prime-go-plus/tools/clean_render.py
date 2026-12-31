"""Render the top drawing without callout bubbles in panel mm: S px per mm, pixel (0,0) = panel (-5, -5) mm.

usage: python3 -I clean_render.py <pdf> <page> <out.png> [S=10] [q4|p18] [--grid]
--grid draws a labelled 10 mm grid (for reading controls by eye)."""
import sys, math
import pymupdf
from PIL import Image, ImageDraw
CAL = {'q4': (44.34, 353.76, 97.92, (14.5, 17.0)), 'p18': (64.68, 536.04, 160.5, (20.0, 27.0))}
pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
S = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
which = sys.argv[5] if len(sys.argv) > 5 else 'q4'
x0p, x1p, y0p, (bmin, bmax) = CAL[which]
K = 411.0 / (x1p - x0p)
src = pymupdf.open(pdf); pg = src[page - 1]; dr = pg.get_drawings()
def is_bubble(d):
    r = d['rect']; f = d.get('fill')
    return f is not None and max(f) < 0.2 and abs(r.width - r.height) < 0.8 and bmin < r.width < bmax
doc = pymupdf.open(); npg = doc.new_page(width=pg.rect.width, height=pg.rect.height); sh = npg.new_shape()
for d in dr:
    if is_bubble(d): continue
    for it in d['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    lc = d.get('lineCap'); lc = max(lc) if isinstance(lc, (list, tuple)) else (lc or 0)
    sh.finish(fill=d.get('fill'), color=d.get('color'), width=d.get('width') or 0, closePath=d.get('closePath', False),
              even_odd=d.get('even_odd', False), fill_opacity=d.get('fill_opacity') or 1, stroke_opacity=d.get('stroke_opacity') or 1,
              lineCap=lc, lineJoin=d.get('lineJoin') or 0)
sh.commit()
clip = pymupdf.Rect(x0p - 5 / K, y0p - 5 / K, x1p + 5 / K, y0p + 285 / K)
zoom = S * K
pix = npg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
if '--grid' in sys.argv:
    g = ImageDraw.Draw(im, 'RGBA')
    for gx in range(0, 420, 10):
        X = (gx + 5) * S; g.line([(X, 0), (X, im.height)], fill=(0, 140, 255, 70 if gx % 50 else 160), width=1); g.text((X + 2, 2), str(gx), fill=(0, 90, 255, 255))
    for gy in range(0, 285, 10):
        Y = (gy + 5) * S; g.line([(0, Y), (im.width, Y)], fill=(0, 140, 255, 70 if gy % 50 else 160), width=1); g.text((2, Y + 2), str(gy), fill=(0, 90, 255, 255))
im.save(out); print(out, im.size, f'K={K:.6f} mm/pt')
