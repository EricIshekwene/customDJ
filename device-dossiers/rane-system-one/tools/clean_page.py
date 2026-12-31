"""Redraw a user-guide vector page without the numbered callout bubbles, at a known px/mm (for reading controls).
usage: python3 -I clean_page.py <pdf> <page 1-based> <clip x0,y0,x1,y1 pt> <origin x,y pt> <mm_per_pt> <px_per_mm> <out.png> [--grid] [--keep-callouts]
Callouts on the SYSTEM ONE guide pages: grey (0.5) or black filled circles about 15 pt across, with a white 16 pt ring
behind them, and white text-span numerals (size > 10 pt). Everything else (filled black outline shapes) is redrawn."""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw
pdf, pno = sys.argv[1], int(sys.argv[2])
clip = [float(v) for v in sys.argv[3].split(',')]; org = [float(v) for v in sys.argv[4].split(',')]
K, ppm, out = float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
keep = '--keep-callouts' in sys.argv
d = fitz.open(pdf); p = d[pno - 1]; R = fitz.Rect(*clip)
nd = fitz.open(); q = nd.new_page(width=p.rect.width, height=p.rect.height); sh = q.new_shape()
def is_callout(path):
    r = path['rect']; f = path.get('fill')
    if f is None: return False
    round_ = abs(r.width - r.height) < 0.6 and 13.5 < r.width < 17.0
    if not round_: return False
    t = ''.join(it[0] for it in path['items'])
    if set(t) - {'c', 'l'}: return False
    if abs(f[0] - 0.5) < 0.02 or f == (1.0, 1.0, 1.0) or tuple(f) == (1.0, 1.0, 1.0): return True
    if f[0] == 0 and t.count('c') <= 8: return True
    return False
n_removed = 0; callouts = []
for path in p.get_drawings():
    r = path['rect']
    if not fitz.Rect(r.x0 - 0.01, r.y0 - 0.01, r.x1 + 0.01, r.y1 + 0.01).intersects(R): continue
    if not keep and is_callout(path): n_removed += 1; callouts.append(fitz.Rect(r)); continue
    for it in path['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    sh.finish(fill=path.get('fill'), color=path.get('color'), width=path.get('width') or 0, closePath=bool(path.get('closePath')), even_odd=bool(path.get('even_odd')), lineCap=0)
sh.commit()
# remove the grey numeral glyph shapes that sit inside a removed bubble (drawn as small 0.289 grey paths)
zoom = ppm * K
pix = q.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=R)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
if '--grid' in sys.argv:
    dr = ImageDraw.Draw(im, 'RGBA'); ox, oy = (org[0] - R.x0) * zoom, (org[1] - R.y0) * zoom
    for mm in range(-60, 800, 5):
        c = (255, 0, 0, 120) if mm % 50 == 0 else ((0, 120, 255, 70) if mm % 10 == 0 else (0, 200, 120, 35))
        dr.line([(ox + mm * ppm, 0), (ox + mm * ppm, im.height)], fill=c, width=1)
        dr.line([(0, oy + mm * ppm), (im.width, oy + mm * ppm)], fill=c, width=1)
im.save(out); print(out, im.size, 'callout paths removed:', n_removed, 'origin px', round((org[0] - R.x0) * zoom, 2), round((org[1] - R.y0) * zoom, 2))
