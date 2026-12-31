"""Redraw the page-28 top drawing without the callout bubbles, as a clean line image in panel mm (round circles).

usage: python3 -I clean_render.py <pdf> <out.png> [px_per_mm=10]
Output covers panel x -5..657 mm, y -62..340 mm; pixel (0,0) = panel (-5, -62) mm. Private (traced from the manual).
Scale as in vec_shapes.py: SX 1.295319, SY 1.288028 mm/pt, origin pt (41.22, 150.78)."""
import sys
import pymupdf as fitz
SY = 391.2 / (410.22 - 106.50); SX = SY * 1.00566; X0, Y0 = 41.22, 150.78
pdf, out = sys.argv[1], sys.argv[2]; S = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
src = fitz.open(pdf)[27]
dst_doc = fitz.open(); dst = dst_doc.new_page(width=src.rect.width, height=src.rect.height)
sh = dst.new_shape(); kept = 0
for dr in src.get_drawings():
    r = dr['rect']
    if r.y0 < 100 or r.y1 > 415: continue
    if dr.get('fill') == (0.0, 0.0, 0.0) and abs(r.width - r.height) < 0.8 and 15.5 < r.width < 18: continue  # callout bubble
    if dr.get('fill') == (1.0, 1.0, 1.0) and r.width < 16 and r.height < 16 and dr.get('color') is None:
        # bubble digits are white fills; keep white fills that are not inside a bubble
        pass
    for it in dr['items']:
        if it[0] == 'l': sh.draw_line(it[1], it[2])
        elif it[0] == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif it[0] == 're': sh.draw_rect(it[1])
        elif it[0] == 'qu': sh.draw_quad(it[1])
    sh.finish(color=dr.get('color'), fill=dr.get('fill'), width=dr.get('width') or 0.1, closePath=dr.get('closePath', False), even_odd=dr.get('even_odd', False))
    kept += 1
sh.commit()
# remove bubble digits: the text spans in the figure are the callout numbers (white glyphs drawn as text)
x0p, y0p = X0 - 5 / SX, Y0 - 62 / SY; x1p, y1p = X0 + 657 / SX, Y0 + 340 / SY
mat = fitz.Matrix(S * SX, 0, 0, S * SY, 0, 0)
pix = dst.get_pixmap(matrix=mat, clip=fitz.Rect(x0p, y0p, x1p, y1p), alpha=False); pix.save(out)
print(kept, 'paths ->', out, pix.width, 'x', pix.height, f'({S} px/mm, origin -5,-62 mm)')
