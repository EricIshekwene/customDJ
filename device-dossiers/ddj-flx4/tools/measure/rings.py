"""Read every path on a manual page with its sub-contours, in panel mm (stroke outlines are filled rings in this
manual, so a drawn line = two contours; the line's centre is their mean).
usage: python3 -I rings.py <pdf> <page 1-based> <out.json> [--x0 --y0 --k]   (default: p.11 top-panel scale)"""
import sys, json
import pymupdf as fitz
a = sys.argv[1:]; pdf, page, out = a[0], int(a[1]), a[2]
def opt(n, dflt): return float(a[a.index(n) + 1]) if n in a else dflt
X0 = opt('--x0', 65.939); Y0 = opt('--y0', 120.72); K = opt('--k', 482.0 / (450.454 - 65.939))
pg = fitz.open(pdf)[page - 1]; res = []
for i, dr in enumerate(pg.get_drawings()):
    subs, cur, last = [], [], None
    for it in dr['items']:
        pts = [p for p in it[1:] if hasattr(p, 'x')]
        if it[0] == 're': r = it[1]; pts = [fitz.Point(r.x0, r.y0), fitz.Point(r.x1, r.y1)]
        if it[0] == 'qu': q = it[1]; pts = [q.ul, q.ur, q.ll, q.lr]
        if last is not None and pts and (abs(pts[0].x - last.x) > 0.01 or abs(pts[0].y - last.y) > 0.01): subs.append(cur); cur = []
        cur += pts; last = pts[-1] if pts else last
    if cur: subs.append(cur)
    con = []
    for s in subs:
        xs = [p.x for p in s]; ys = [p.y for p in s]
        con.append([round((min(xs) - X0) * K, 3), round((min(ys) - Y0) * K, 3), round((max(xs) - X0) * K, 3), round((max(ys) - Y0) * K, 3)])
    f = dr.get('fill'); fill = None if f is None else ('D' if f[0] < 0.3 else ('R' if f[0] > 0.9 and f[1] < 0.3 else ('W' if f[0] > 0.95 else 'L')))
    res.append({'i': i, 'fill': fill, 'types': ''.join(it[0] for it in dr['items']), 'contours': con})
json.dump({'pdf': pdf, 'page': page, 'x0_pt': X0, 'y0_pt': Y0, 'mm_per_pt': K, 'paths': res}, open(out, 'w'))
print(len(res), 'paths ->', out, 'K', K)
