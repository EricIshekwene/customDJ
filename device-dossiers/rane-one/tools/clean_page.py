"""Redraw a manual vector page without the numbered callout bubbles (for reading controls), at a known px/mm.
usage: python3 -I clean_page.py <pdf> <page 1-based> <clip x0,y0,x1,y1 pt> <origin x,y pt> <mm_per_pt> <px_per_mm> <out.png> [--grid]
Callouts on these pages are black-filled circles with a white 0.5 pt stroke; their numbers are text spans inside them."""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw
pdf, pno, clip, org, K, ppm, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], [float(v) for v in sys.argv[4].split(',')], float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
d = fitz.open(pdf); p = d[pno - 1]; R = fitz.Rect(*clip)
nd = fitz.open(); q = nd.new_page(width=p.rect.width, height=p.rect.height); sh = q.new_shape()
callouts = []
for path in p.get_drawings():
    r = path['rect']
    if not fitz.Rect(r.x0 - 0.01, r.y0 - 0.01, r.x1 + 0.01, r.y1 + 0.01).intersects(R): continue  # lines have empty rects
    f, s = path.get('fill'), path.get('color')
    if f is not None and s is not None and f[0] < 0.2 and s[0] == 1.0 and ''.join(it[0] for it in path['items']) == 'cccc' and 12 < r.width < 18 and abs(r.width - r.height) < 0.3:
        callouts.append(r); continue
    for it in path['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    sh.finish(fill=f, color=s, width=path.get('width') or 0.2, closePath=bool(path.get('closePath')), even_odd=bool(path.get('even_odd')), lineCap=0)
sh.commit()
for b in p.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for sp in l['spans']:
            bb = fitz.Rect(sp['bbox'])
            if not bb.intersects(R) or not sp['text'].strip(): continue
            c = fitz.Point((bb.x0 + bb.x1) / 2, (bb.y0 + bb.y1) / 2)
            if any(cr.contains(c) for cr in callouts): continue
            q.insert_text(sp['origin'], sp['text'], fontsize=sp['size'], fontname='helv', color=tuple(((sp['color'] >> 16) & 255) / 255 for _ in range(1)) * 3 if False else (0, 0, 0))
zoom = ppm * K
pix = q.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=R)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
if '--grid' in sys.argv:
    dr = ImageDraw.Draw(im, 'RGBA'); ox, oy = (org[0] - R.x0) * zoom, (org[1] - R.y0) * zoom
    for mm in range(-50, 700, 5):
        c = (255, 0, 0, 120) if mm % 50 == 0 else ((0, 120, 255, 70) if mm % 10 == 0 else (0, 200, 120, 35))
        dr.line([(ox + mm * ppm, 0), (ox + mm * ppm, im.height)], fill=c, width=1)
        dr.line([(0, oy + mm * ppm), (im.width, oy + mm * ppm)], fill=c, width=1)
im.save(out); print(out, im.size, 'callouts removed:', len(callouts), 'origin px', round((org[0] - R.x0) * zoom, 2), round((org[1] - R.y0) * zoom, 2))
