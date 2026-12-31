"""Re-draw a manual page's vector paths into a new PDF without the numbered callout bubbles and their leader lines
(and without real text: the callout numbers are text, the panel legends are paths and stay).
usage: python3 -I tools/clean_page.py <pdf> <page 1-based> <out.pdf>
Callouts on the SEVENTY guide v1.3: black discs with a white 0.66-0.79 pt stroke (bubbles), leader lines drawn as a 2.6-3.2 pt
black stroke over a 4.6-5.6 pt white halo. The drawing itself uses 0.2-0.4 pt strokes. Adapted from the
rane-seventy-two-mkii worker's script (copied, not imported)."""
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
    is_bubble = fill and col and abs(col[0] - 1) < 1e-3 and 0.6 < w < 1.0
    is_leader = w > 2.5
    if is_bubble or is_leader: skipped += 1; continue
    for it in dr['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    lc = dr.get('lineCap')
    sh.finish(color=col, fill=fill, width=w if col else 0, closePath=dr.get('closePath', False),
              even_odd=dr.get('even_odd', False), fill_opacity=dr.get('fill_opacity') or 1, stroke_opacity=dr.get('stroke_opacity') or 1,
              lineCap=max(lc) if isinstance(lc, (list, tuple)) else (lc or 0))
    kept += 1
sh.commit()
nd.save(out); print('kept', kept, 'skipped', skipped, '->', out)
