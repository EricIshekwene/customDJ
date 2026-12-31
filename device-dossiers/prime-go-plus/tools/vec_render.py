"""Redraw a manual drawing page without its callout bubbles, so the panel can be read and overlaid cleanly.

usage: python3 -I vec_render.py <pdf> <page 1-based> <out.png> [--dpi 600] [--clip x0,y0,x1,y1 (pt)] [--bubble 14.5,17]
Callout bubbles are filled black near-circles whose size (pt) is inside the --bubble range; they are skipped (with --inside,
anything fully inside them too). Text spans (the callout numbers) are not redrawn. The PDF in raw/ is only read, never run.
"""
import sys, math
import pymupdf

a = sys.argv[1:]
pdf, page, out = a[0], int(a[1]), a[2]
dpi = int(a[a.index('--dpi') + 1]) if '--dpi' in a else 600
clip = [float(v) for v in a[a.index('--clip') + 1].split(',')] if '--clip' in a else None
bmin, bmax = [float(v) for v in a[a.index('--bubble') + 1].split(',')] if '--bubble' in a else (14.5, 17.0)

src = pymupdf.open(pdf); pg = src[page - 1]
dr = pg.get_drawings()
def is_bubble(d):
    r = d['rect']; f = d.get('fill')
    return f is not None and max(f) < 0.2 and abs(r.width - r.height) < 0.8 and bmin < r.width < bmax
bub = [d['rect'] for d in dr if is_bubble(d)]
def inside(r):
    cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
    for b in bub:
        bx, by, rr = (b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2, b.width / 2
        if math.hypot(cx - bx, cy - by) < rr - 0.2 and r.width < b.width and r.height < b.height: return True
    return False

doc = pymupdf.open(); np_ = doc.new_page(width=pg.rect.width, height=pg.rect.height)
sh = np_.new_shape(); skipped = 0
for d in dr:
    if is_bubble(d) or ('--inside' in a and inside(d['rect'])): skipped += 1; continue
    for it in d['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    sh.finish(fill=d.get('fill'), color=d.get('color'), width=d.get('width') or 0, closePath=d.get('closePath', False),
              even_odd=d.get('even_odd', False), fill_opacity=d.get('fill_opacity') or 1, stroke_opacity=d.get('stroke_opacity') or 1,
              lineCap=max(d.get('lineCap') or [0]) if isinstance(d.get('lineCap'), (list, tuple)) else (d.get('lineCap') or 0),
              lineJoin=d.get('lineJoin') or 0)
sh.commit()
kw = {'dpi': dpi}
if clip: kw['clip'] = pymupdf.Rect(*clip)
np_.get_pixmap(**kw).save(out)
print(f'{len(bub)} bubbles, {skipped} paths skipped -> {out} ({dpi / 72:.4f} px per pt, clip origin {clip[:2] if clip else [0, 0]})')
