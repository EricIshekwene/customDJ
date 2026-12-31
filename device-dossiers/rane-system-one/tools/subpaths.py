"""Split every vector path of a guide page into closed sub-paths and write their bboxes in panel mm.
usage: python3 -I subpaths.py <pdf> <page 1-based> <origin x,y pt> <mm_per_pt> <out.json>
Each sub-path: x0 y0 x1 y1 (mm, origin = rear-left top corner), cx cy w d, n items, kinds ('c' curves / 'l' lines),
fill grey level, path index. Callout bubbles (see clean_page.py) are skipped."""
import sys, json
import pymupdf as fitz
pdf, pno = sys.argv[1], int(sys.argv[2]); ox, oy = [float(v) for v in sys.argv[3].split(',')]; K = float(sys.argv[4]); out = sys.argv[5]
d = fitz.open(pdf); p = d[pno - 1]
def is_callout(path):
    r = path['rect']; f = path.get('fill')
    if f is None or not (abs(r.width - r.height) < 0.6 and 13.5 < r.width < 17.0): return False
    t = ''.join(it[0] for it in path['items'])
    if set(t) - {'c', 'l'}: return False
    return abs(f[0] - 0.5) < 0.02 or tuple(f) == (1.0, 1.0, 1.0) or (f[0] == 0 and t.count('c') <= 8)
rows = []
for pi, path in enumerate(p.get_drawings()):
    if is_callout(path): continue
    f = path.get('fill'); g = None if f is None else round(f[0], 3)
    sub = []; last = None
    def flush():
        if not sub: return
        xs = [q[0] for q in sub_pts]; ys = [q[1] for q in sub_pts]
        x0, x1, y0, y1 = (min(xs) - ox) * K, (max(xs) - ox) * K, (min(ys) - oy) * K, (max(ys) - oy) * K
        kinds = ''.join(sub)
        rows.append({'pi': pi, 'x0': round(x0, 3), 'y0': round(y0, 3), 'x1': round(x1, 3), 'y1': round(y1, 3), 'cx': round((x0 + x1) / 2, 3), 'cy': round((y0 + y1) / 2, 3),
                     'w': round(x1 - x0, 3), 'd': round(y1 - y0, 3), 'nc': kinds.count('c'), 'nl': kinds.count('l'), 'fill': g})
    sub_pts = []
    for it in path['items']:
        pts = [q for q in it[1:] if hasattr(q, 'x')]
        if it[0] == 're':
            r = it[1]; pts = [fitz.Point(r.x0, r.y0), fitz.Point(r.x1, r.y1)]
        if it[0] == 'qu':
            qd = it[1]; pts = [qd.ul, qd.ur, qd.ll, qd.lr]
        if not pts: continue
        s = pts[0]
        if last is not None and (abs(s.x - last.x) > 1e-3 or abs(s.y - last.y) > 1e-3):
            flush(); sub = []; sub_pts = []
        sub.append(it[0]); sub_pts.extend([(q.x, q.y) for q in pts]); last = pts[-1]
        if it[0] in ('re', 'qu'): flush(); sub = []; sub_pts = []; last = None
    flush()
json.dump(rows, open(out, 'w')); print(len(rows), 'sub-paths ->', out)
