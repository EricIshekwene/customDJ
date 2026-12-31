"""Redraw the page-6 top drawing without callout bubbles, true to panel mm (non-uniform page scale undone).

usage: python3 -I clean_mm.py <pdf> <out.png> [px_per_mm=10]
Output covers panel x -5..735 mm, y -62..436 mm; pixel (0,0) = panel (-5, -62) mm. Private (traced from the manual)."""
import sys
import pymupdf as fitz
KX = 728.47 / (529.834 - 64.729); KY = KX * 1.0161; X0, Y0 = 64.729, 212.153
pdf, out = sys.argv[1], sys.argv[2]; S = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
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
clip = fitz.Rect(X0 - 5 / KX, Y0 - 62 / KY, X0 + 735 / KX, Y0 + 436 / KY)
pix = dst.get_pixmap(matrix=fitz.Matrix(S * KX, S * KY), clip=clip, alpha=False); pix.save(out)
print('->', out, pix.width, 'x', pix.height, f'({S} px/mm, origin -5,-62 mm)')
