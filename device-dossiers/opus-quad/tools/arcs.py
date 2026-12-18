"""Fit circles to every curved path of the dimension sheet's top view (sampled Bezier points), cluster them, write mm.
usage: python3 -I arcs.py <dimension pdf> <out.json> [top|front|rear]
top: x = (pt_x - 974.39) / k, y = (pt_y - 948.56) / k, k = 72 / 25.4 (the sheet is 1:1).
front: x as top, 'y' = z above the desk = (2770.45 - pt_y) / k (desk 0.98 mm below the 40 mm dimension's extension-line start; housing top 142.0).
rear (drawn upside down above the top view): x_rear_view = (3598.36 - pt_x) / k ... see build notes; 'y' = z = (pt_y - Zr) / k."""
import sys, json, numpy as np, pymupdf
K = 72 / 25.4
VIEW = sys.argv[3] if len(sys.argv) > 3 else 'top'
BOX = {'top': (960, 700, 3620, 2160), 'front': (960, 2330, 3620, 2800), 'rear': (960, 60, 3620, 600)}[VIEW]
doc = pymupdf.open(sys.argv[1]); pg = doc[0]
def bez(p0, p1, p2, p3, n=8):
    t = np.linspace(0, 1, n)[:, None]; P = [np.array([q.x, q.y]) for q in (p0, p1, p2, p3)]
    return ((1 - t) ** 3) * P[0] + 3 * ((1 - t) ** 2) * t * P[1] + 3 * (1 - t) * t * t * P[2] + t ** 3 * P[3]
def fit(pts):
    x, y = pts[:, 0], pts[:, 1]; A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x * x + y * y
    s, *_ = np.linalg.lstsq(A, b, rcond=None); cx, cy = s[0], s[1]; r = np.sqrt(s[2] + cx * cx + cy * cy)
    res = np.abs(np.hypot(x - cx, y - cy) - r).max(); return cx, cy, r, res
out = []
for i, dr in enumerate(pg.get_drawings()):
    r = dr['rect']
    if r.x0 < BOX[0] or r.x1 > BOX[2] or r.y0 < BOX[1] or r.y1 > BOX[3]: continue
    pts = []
    for it in dr['items']:
        if it[0] == 'c': pts.append(bez(*it[1:5]))
    if not pts: continue
    P = np.vstack(pts)
    if VIEW == 'top': P = (P - [974.39, 948.56]) / K
    elif VIEW == 'front': P = np.c_[(P[:, 0] - 974.39) / K, (2770.45 - P[:, 1]) / K]
    else: P = np.c_[(P[:, 0] - 974.39) / K, P[:, 1] / K]
    if len(P) < 6: continue
    span = np.ptp(P, axis=0).max()
    if span < 1.2: continue
    cx, cy, rr, res = fit(P)
    if not (0.6 < rr < 140) or res > max(0.06, rr * 0.012): continue
    # arc coverage (degrees)
    ang = np.degrees(np.arctan2(P[:, 1] - cy, P[:, 0] - cx)); ang = np.sort((ang + 360) % 360); gaps = np.diff(np.r_[ang, ang[0] + 360]); cov = 360 - gaps.max()
    if cov < 60: continue
    out.append({'i': i, 'x': round(cx, 3), 'y': round(cy, 3), 'dia': round(2 * rr, 3), 'cov': round(cov), 'fill': dr.get('fill'), 'stroke': dr.get('color'), 'res': round(res, 3)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'arcs ->', sys.argv[2])
