"""Fit the platter circles on the partner's straight-down render: unwrap around a guessed centre, take the mean radial
profile over clean angles, pick edges, then refit each edge as a circle (least squares on per-angle edge points).
usage: python3 -I platter_fit.py <render> <cx> <cy> <out.json>"""
import sys, json, math, numpy as np, cv2
src, cx, cy, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
g = cv2.cvtColor(cv2.imread(src), cv2.COLOR_BGR2GRAY).astype(np.float32)
RMAX = 300; NA = 720
def polar(cx, cy):
    r = np.arange(0, RMAX, 0.5); a = np.linspace(0, 2 * np.pi, NA, endpoint=False)
    X = (cx + np.outer(np.cos(a), r)).astype(np.float32); Y = (cy + np.outer(np.sin(a), r)).astype(np.float32)
    return cv2.remap(g, X, Y, cv2.INTER_LINEAR), r, a
def fit_circle(pts):
    x, y = pts[:, 0], pts[:, 1]; A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x ** 2 + y ** 2
    c, *_ = np.linalg.lstsq(A, b, rcond=None); r = math.sqrt(c[2] + c[0] ** 2 + c[1] ** 2); return c[0], c[1], r
P, r, a = polar(cx, cy)
prof = np.median(P, axis=0)
d = np.diff(cv2.GaussianBlur(prof.reshape(1, -1), (1, 5), 1.0).ravel())
print('radial median profile (r px: value) every 5 px:')
print(' '.join(f'{int(r[i])}:{int(prof[i])}' for i in range(0, len(r), 10)))
res = {}
def edge_ring(r0, r1, sign, name):
    pts = []
    for k, ang in enumerate(a):
        seg = P[k]; i0, i1 = int(r0 * 2), int(r1 * 2)
        dd = np.diff(cv2.GaussianBlur(seg.reshape(1, -1), (1, 5), 1.0).ravel())[i0:i1] * sign
        j = int(np.argmax(dd));
        if dd[j] < 6: continue
        rr = r[i0 + j] + 0.25; pts.append([cx + rr * math.cos(ang), cy + rr * math.sin(ang)])
    pts = np.array(pts)
    for _ in range(3):
        fx, fy, fr = fit_circle(pts); e = np.abs(np.hypot(pts[:, 0] - fx, pts[:, 1] - fy) - fr)
        pts = pts[e < max(1.5, 2.5 * np.median(e))]
    fx, fy, fr = fit_circle(pts); e = np.abs(np.hypot(pts[:, 0] - fx, pts[:, 1] - fy) - fr)
    res[name] = {'cx': round(fx, 2), 'cy': round(fy, 2), 'r': round(fr, 2), 'n': len(pts), 'rms': round(float(np.sqrt((e ** 2).mean())), 2)}
    print(name, res[name])
for spec in sys.argv[5:]:
    nm, r0, r1, s = spec.split(':'); edge_ring(float(r0), float(r1), int(s), nm)
json.dump(res, open(out, 'w'), indent=1)
