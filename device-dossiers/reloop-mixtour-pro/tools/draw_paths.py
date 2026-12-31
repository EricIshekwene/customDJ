"""Draw every vector path of a manual page (no raster images) so the vector-only content can be seen.
usage: python3 -I draw_paths.py <pdf> <page 1-based> <out.png> [scale px/pt] [x0 y0 x1 y1 clip in pt]"""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw
pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
k = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
clip = list(map(float, sys.argv[5:9])) if len(sys.argv) > 8 else None
pg = fitz.open(pdf)[page - 1]
W, H = pg.rect.width, pg.rect.height
ox, oy = (clip[0], clip[1]) if clip else (0, 0)
cw, ch = ((clip[2] - clip[0]), (clip[3] - clip[1])) if clip else (W, H)
im = Image.new('RGB', (int(cw * k), int(ch * k)), 'white'); dr = ImageDraw.Draw(im)
P = lambda p: ((p.x - ox) * k, (p.y - oy) * k)
def col(c):
    return tuple(int(v * 255) for v in c) if c else None
for d in pg.get_drawings():
    pts = []
    for it in d['items']:
        if it[0] == 'l': pts += [P(it[1]), P(it[2])]
        elif it[0] == 'c':
            a, b, c, e = it[1:5]
            for t in [i / 12 for i in range(13)]:
                x = (1-t)**3*a.x + 3*(1-t)**2*t*b.x + 3*(1-t)*t*t*c.x + t**3*e.x
                y = (1-t)**3*a.y + 3*(1-t)**2*t*b.y + 3*(1-t)*t*t*c.y + t**3*e.y
                pts.append(((x - ox) * k, (y - oy) * k))
        elif it[0] == 're':
            r = it[1]; pts += [P(r.tl), P(r.tr), P(r.br), P(r.bl), P(r.tl)]
        elif it[0] == 'qu':
            q = it[1]; pts += [P(q.ul), P(q.ur), P(q.lr), P(q.ll), P(q.ul)]
    if len(pts) < 2: continue
    f = col(d.get('fill')); s = col(d.get('color'))
    if f and len(pts) > 2: dr.polygon(pts, fill=f)
    if s: dr.line(pts, fill=s, width=max(1, int((d.get('width') or 0.3) * k)))
im.save(out); print('wrote', out, im.size)
