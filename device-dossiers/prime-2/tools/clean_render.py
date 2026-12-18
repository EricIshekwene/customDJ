"""Redraw the page-13 top drawing without the callout bubbles, as a clean line image in panel mm.

usage: python3 -I tools/clean_render.py <guide pdf> <out.png> [px_per_mm=10]
Output covers panel x -5..650 mm, y -45..385 mm; pixel (0,0) = panel (-5, -45) mm. Private (traced from the manual)."""
import sys
import pymupdf as fitz
K = 644.8 / (543.749 - 53.273); X0, Y0 = 53.273, 133.92
pdf, out = sys.argv[1], sys.argv[2]; S = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
src = fitz.open(pdf)[12]
dark = lambda f: f is not None and max(f) < 0.2
bub = [dr['rect'] for dr in src.get_drawings() if dark(dr.get('fill')) and abs(dr['rect'].width - dr['rect'].height) < 0.6 and 14.0 < dr['rect'].width < 17.5]
def in_bub(r):
    cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
    return any(b.x0 - 0.2 <= r.x0 and r.x1 <= b.x1 + 0.2 and b.y0 - 0.2 <= r.y0 and r.y1 <= b.y1 + 0.2 for b in bub)
dst_doc = fitz.open(); dst = dst_doc.new_page(width=src.rect.width, height=src.rect.height)
sh = dst.new_shape(); kept = 0
for dr in src.get_drawings():
    r = dr['rect']
    if r.y0 < 100 or r.y1 > 425: continue
    if in_bub(r): continue  # bubble disc, its outline ring and its digits
    for it in dr['items']:
        if it[0] == 'l': sh.draw_line(it[1], it[2])
        elif it[0] == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif it[0] == 're': sh.draw_rect(it[1])
        elif it[0] == 'qu': sh.draw_quad(it[1])
    sh.finish(color=dr.get('color'), fill=dr.get('fill'), width=dr.get('width') or 0.1, closePath=dr.get('closePath', False), even_odd=dr.get('even_odd', False))
    kept += 1
sh.commit()
clip = fitz.Rect(X0 - 5 / K, Y0 - 45 / K, X0 + 650 / K, Y0 + 385 / K)
pix = dst.get_pixmap(matrix=fitz.Matrix(S * K, S * K), clip=clip, alpha=False); pix.save(out)
print(kept, 'paths ->', out, pix.width, 'x', pix.height, f'({S} px/mm, origin -5,-45 mm)')
