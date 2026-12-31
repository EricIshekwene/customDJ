"""Print the outline points of the white silhouette path of a front/rear elevation in mm, within a u range.
usage: python3 -I silhouette.py <pdf> <page> <body x0 pt> <body x1 pt> <desk y pt> <silhouette top y pt> u0 u1"""
import sys
import pymupdf as fitz
a = sys.argv[1:]; pg = fitz.open(a[0])[int(a[1]) - 1]; bx0, bx1, desk, ytop = map(float, a[2:6]); u0, u1 = map(float, a[6:8])
S = 736.0 / (bx1 - bx0)
for dr in pg.get_drawings():
    r = dr['rect']
    if abs(r.y0 - ytop) < 0.02 and r.width > 300:
        pts = []
        for it in dr['items']:
            for q in it[1:]:
                if hasattr(q, 'x'): pts.append(((q.x - bx0) * S, (desk - q.y) * S))
        out = []
        for u, z in pts:
            if u0 <= u <= u1 and (not out or abs(out[-1][0] - u) > 0.05 or abs(out[-1][1] - z) > 0.05): out.append((u, z))
        print(' '.join('(%.2f,%.2f)' % p for p in out))
