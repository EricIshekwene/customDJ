"""Redraw the manual's p.6 top-panel drawing without the numbered callout bubbles, in the panel mm frame.
usage: python3 -I clean_p6.py <pdf> <out.png> [px_per_mm=20] [--grid]
Origin = rear-left corner of the drawn body (outer edge lines x 204.093 pt, y 200.213 pt); scale = published width
368 mm over the drawn width 157.04 pt. Callouts = black filled circles 11.77 pt across; every path and text span whose
centre lies inside one is dropped. Adapted from rane-one-mkii/tools/clean_page.py."""
import sys, math
import pymupdf
from PIL import Image, ImageDraw
pdf, out = sys.argv[1], sys.argv[2]; ppm = float(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else 20.0
X0, X1, Y0, Y1 = 204.093, 361.133, 200.213, 375.214
K = 368.0 / (X1 - X0)
src = pymupdf.open(pdf); pg = src[5]; dr = pg.get_drawings()
calls = []
for p in dr:
    r = p['rect']
    if p.get('fill') is not None and abs(r.width - 11.765) < 0.3 and abs(r.height - 11.765) < 0.3: calls.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, r.width / 2 + 0.25))
def inside(x, y): return any(math.hypot(x - cx, y - cy) <= rr for cx, cy, rr in calls)
doc = pymupdf.open(); q = doc.new_page(width=pg.rect.width, height=pg.rect.height); sh = q.new_shape()
for p in dr:
    r = p['rect']
    if inside((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2): continue
    for it in p['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    fill = p.get('fill')
    sh.finish(color=p.get('color'), fill=fill, width=p.get('width') or 0.1, closePath=p.get('closePath', False), even_odd=p.get('even_odd', False))
sh.commit()
for b in pg.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for s in l['spans']:
            bb = s['bbox']; cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            if not s['text'].strip() or inside(cx, cy): continue
            q.insert_text(s['origin'], s['text'], fontsize=s['size'], fontname='helv', color=(0, 0, 0))
z = ppm * K
pix = q.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=pymupdf.Rect(X0 - 2 / K, Y0 - 2 / K, X1 + 2 / K, Y1 + 2 / K))
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
# shift so that px (0,0) = panel (0,0): the clip started 2 mm before the origin
im = im.crop((int(round(2 * ppm)), int(round(2 * ppm)), im.width, im.height))
if '--grid' in sys.argv:
    g = ImageDraw.Draw(im, 'RGBA')
    for mm in range(0, 420, 5):
        c = (255, 0, 0, 110) if mm % 50 == 0 else ((0, 120, 255, 70) if mm % 10 == 0 else (0, 200, 120, 30))
        g.line([(mm * ppm, 0), (mm * ppm, im.height)], fill=c); g.line([(0, mm * ppm), (im.width, mm * ppm)], fill=c)
im.save(out); print(out, im.size, 'callouts removed', len(calls), 'px/mm', ppm)
