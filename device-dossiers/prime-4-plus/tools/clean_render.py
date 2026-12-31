"""Redraw the guide's page-6 top drawing (v5.4.0) without the callout bubbles, in page points.

usage: python3 -I clean_render.py <pdf> <page> <out.png> <x0,y0,x1,y1 pt clip> [px_per_pt=10]
Bubbles = filled discs (0.137, 0.122, 0.125) about 13.8 pt wide and their white rings; the bubble digits are text
and are not redrawn. Private (traced from the manual)."""
import sys
import pymupdf as fitz
pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
x0, y0, x1, y1 = map(float, sys.argv[4].split(','))
S = float(sys.argv[5]) if len(sys.argv) > 5 else 10.0
src = fitz.open(pdf)[page - 1]
dst_doc = fitz.open(); dst = dst_doc.new_page(width=src.rect.width, height=src.rect.height)
sh = dst.new_shape(); kept = 0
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
    kept += 1
sh.commit()
pix = dst.get_pixmap(matrix=fitz.Matrix(S, S), clip=fitz.Rect(x0, y0, x1, y1), alpha=False); pix.save(out)
print(kept, 'paths ->', out, pix.width, 'x', pix.height, f'({S} px/pt, origin {x0},{y0} pt)')
