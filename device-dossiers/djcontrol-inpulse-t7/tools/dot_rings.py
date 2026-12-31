"""Fit the strobe-dot rings of each platter on the straight-down render: bright blobs (the printed triangles) in an annulus
around a guessed centre, grouped by radius, each group fitted as a circle. usage: dot_rings.py <render> cx cy r0 r1"""
import sys, math, numpy as np, cv2
src, cx, cy, r0, r1 = sys.argv[1], *map(float, sys.argv[2:6])
img = cv2.imread(src); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
m = (g > 140).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
pts = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 3 or a > 60 or w > 12 or h > 12: continue
    px, py = cen[i]; r = math.hypot(px - cx, py - cy)
    if r0 <= r <= r1: pts.append((px, py, r, a))
pts = np.array(pts)
def fit(p):
    x, y = p[:, 0], p[:, 1]; A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x ** 2 + y ** 2
    c, *_ = np.linalg.lstsq(A, b, rcond=None); return c[0], c[1], math.sqrt(c[2] + c[0] ** 2 + c[1] ** 2)
# histogram of radii
h, e = np.histogram(pts[:, 2], bins=np.arange(r0, r1 + 1, 1.0))
print('radius histogram:', ' '.join(f'{int(e[i])}:{h[i]}' for i in range(len(h)) if h[i]))
fx, fy, fr = fit(pts[:, :2]); print('all dots fit', round(fx, 2), round(fy, 2), round(fr, 2), len(pts))
for _ in range(2):
    rr = np.hypot(pts[:, 0] - fx, pts[:, 1] - fy)
    print('radii about the fit centre:', np.round(np.percentile(rr, [5, 25, 50, 75, 95]), 1))
    # split into rings by gaps in radius
    order = np.sort(rr); gaps = np.where(np.diff(order) > 2.0)[0]
    edges = [order[0] - 0.1] + [(order[i] + order[i + 1]) / 2 for i in gaps] + [order[-1] + 0.1]
    for k in range(len(edges) - 1):
        sel = pts[(rr > edges[k]) & (rr <= edges[k + 1])]
        if len(sel) < 20: continue
        a, b, c = fit(sel[:, :2]); print(f'  ring {k}: n={len(sel)} centre=({a:.2f},{b:.2f}) r={c:.2f}')
    break
