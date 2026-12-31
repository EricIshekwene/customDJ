"""Redraw one vector page of the X1850 user guide without the numbered callouts (white-rimmed dark discs and their
white numbers), so the drawing can be read and overlaid cleanly.

usage: python3 -I redraw_clean.py <manual.pdf> <page 1-based> <clip x0,y0,x1,y1 in pt> <zoom px per pt> <out.png>
"""
import sys
import pymupdf as fitz

src, pno, clip, zoom, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], float(sys.argv[4]), sys.argv[5]
doc = fitz.open(src); pg = doc[pno - 1]; R = fitz.Rect(*clip)
nd = fitz.open(); npg = nd.new_page(width=pg.rect.width, height=pg.rect.height)
sh = npg.new_shape(); sh.draw_rect(npg.rect); sh.finish(fill=(1, 1, 1), color=None)


def is_callout(p):
    f, c, r = p.get('fill'), p.get('color'), p['rect']
    return (f is not None and abs(f[0] - 0.1367) < 0.01 and c is not None and min(c) > 0.95
            and 11.5 < r.width < 15 and abs(r.width - r.height) < 0.3)


skipped = 0
for p in pg.get_drawings():
    r = p['rect']
    if not r.intersects(R): continue
    if is_callout(p): skipped += 1; continue
    for it in p['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    sh.finish(fill=p.get('fill'), color=p.get('color'), width=p.get('width') or 0.3, closePath=bool(p.get('closePath')),
              even_odd=bool(p.get('even_odd')), fill_opacity=p.get('fill_opacity') or 1, stroke_opacity=p.get('stroke_opacity') or 1,
              lineCap=0)
sh.commit()
pix = npg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=R, alpha=False); pix.save(out)
print(out, pix.width, pix.height, 'callouts skipped', skipped)
