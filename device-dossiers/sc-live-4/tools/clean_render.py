"""Redraw the page-23 top drawing without the callout bubbles, as a clean line image in panel mm.

usage: python3 -I clean_render.py <pdf> <out.png> [px_per_mm=10]
Output covers panel x -5..724 mm, y -65..351 mm; pixel (0,0) = panel (-5, -65) mm. Private (traced from the manual)."""
import sys
import pymupdf as fitz
K = 718.8 / (555.54 - 44.28); X0, Y0 = 44.28, 148.26
pdf, out = sys.argv[1], sys.argv[2]; S = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
src = fitz.open(pdf)[22]
dst_doc = fitz.open(); dst = dst_doc.new_page(width=src.rect.width, height=src.rect.height)
sh = dst.new_shape(); kept = 0
for dr in src.get_drawings():
    r = dr['rect']
    if r.y0 < 95 or r.y1 > 400: continue
    if dr.get('fill') == (0.0, 0.0, 0.0) and abs(r.width - r.height) < 0.6 and 14.5 < r.width < 16: continue  # callout bubble
    if dr.get('fill') == (0.0, 0.0, 0.0) and dr.get('color') == (1.0, 1.0, 1.0): continue
    for it in dr['items']:
        if it[0] == 'l': sh.draw_line(it[1], it[2])
        elif it[0] == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif it[0] == 're': sh.draw_rect(it[1])
        elif it[0] == 'qu': sh.draw_quad(it[1])
    fill = dr.get('fill'); col = dr.get('color')
    sh.finish(color=col, fill=fill, width=dr.get('width') or 0.1, closePath=dr.get('closePath', False), even_odd=dr.get('even_odd', False))
    kept += 1
sh.commit()
clip = fitz.Rect(X0 - 5 / K, Y0 - 65 / K, X0 + 724 / K, Y0 + 351 / K)
pix = dst.get_pixmap(matrix=fitz.Matrix(S * K, S * K), clip=clip, alpha=False); pix.save(out)
print(kept, 'paths ->', out, pix.width, 'x', pix.height, f'({S} px/mm, origin -5,-65 mm)')
