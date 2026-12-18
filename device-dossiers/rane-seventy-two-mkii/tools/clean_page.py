"""Re-draw a manual page's vector paths into a new PDF, leaving out the numbered callout bubbles and their leader
lines (and all real text), so the drawing underneath can be read.
usage: python3 -I clean_page.py <pdf> <page 1-based> <out.pdf>
Callouts on the MKII guide: filled dark circles with a white 0.77-0.91 pt stroke (the bubbles) and the leader lines
(stroke wider than 2.5 pt; the drawing itself uses 0.22-0.26 pt)."""
import sys
import pymupdf
src, pno, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
doc = pymupdf.open(src); pg = doc[pno - 1]
nd = pymupdf.open(); np_ = nd.new_page(width=pg.rect.width, height=pg.rect.height)
skipped = kept = 0
sh = np_.new_shape()
for dr in pg.get_drawings():
    w = dr.get('width') or 0
    col = dr.get('color'); fill = dr.get('fill')
    is_bubble = fill and col and abs(col[0] - 1) < 1e-3 and 0.7 < w < 1.0
    is_leader = w > 2.5
    r = dr['rect']; types = ''.join(it[0] for it in dr['items'])
    is_disc = fill and not col and types == 'cccc' and 14 < r.width < 19 and abs(r.width - r.height) < 0.5 and fill[0] < 0.3
    if is_bubble or is_leader or is_disc: skipped += 1; continue
    for it in dr['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    sh.finish(color=col, fill=fill, width=w if col else 0, closePath=dr.get('closePath', False),
              even_odd=dr.get('even_odd', False), fill_opacity=dr.get('fill_opacity') or 1, stroke_opacity=dr.get('stroke_opacity') or 1,
              lineCap=max(dr.get('lineCap') or (0,)) if isinstance(dr.get('lineCap'), (list, tuple)) else (dr.get('lineCap') or 0))
    kept += 1
sh.commit()
nd.save(out); print('kept', kept, 'skipped', skipped, '->', out)
