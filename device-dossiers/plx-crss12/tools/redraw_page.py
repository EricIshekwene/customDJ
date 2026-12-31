"""Redraw one PDF page's vector paths without the callout layer (red leader frames and their white halos), then render.
usage: python3 -I redraw_page.py <pdf> <page 1-based> <out.png> <dpi> [x0 y0 x1 y1 clip in pt]
Paths stroked red (#ed1c24-like) or stroked white with width > 1.5 pt are skipped. Text is not redrawn except spans
that are not callout numbers (black text inside the clip)."""
import sys
import pymupdf as fitz
a = sys.argv[1:]; src = fitz.open(a[0]); pg = src[int(a[1]) - 1]; out = a[2]; dpi = int(a[3])
clip = fitz.Rect(*map(float, a[4:8])) if len(a) >= 8 else pg.rect
doc = fitz.open(); np_ = doc.new_page(width=pg.rect.width, height=pg.rect.height)
def is_callout(dr):
    c = dr.get('color'); w = dr.get('width') or 0
    if c and c[0] > 0.8 and c[1] < 0.3 and c[2] < 0.3: return True
    if c and min(c) > 0.95 and w > 1.5 and not dr.get('fill'): return True
    return False
n = 0
for dr in pg.get_drawings():
    if is_callout(dr): continue
    sh = np_.new_shape()
    for it in dr['items']:
        if it[0] == 'l': sh.draw_line(it[1], it[2])
        elif it[0] == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif it[0] == 're': sh.draw_rect(it[1])
        elif it[0] == 'qu': sh.draw_quad(it[1])
    sh.finish(color=dr.get('color'), fill=dr.get('fill'), width=dr.get('width') or 0, closePath=dr.get('closePath', False),
              even_odd=dr.get('even_odd', False), lineCap=max(dr.get('lineCap') or [0]) if isinstance(dr.get('lineCap'), (list, tuple)) else (dr.get('lineCap') or 0))
    sh.commit(); n += 1
np_.get_pixmap(dpi=dpi, clip=clip).save(out)
print('redrew', n, 'paths ->', out)
