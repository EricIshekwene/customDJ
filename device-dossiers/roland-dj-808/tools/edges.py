"""Sub-pixel body edges on a white-background render. usage: python3 -I edges.py <img> x0 x1 y0 y1 [thr]
Fits straight lines to the left/right edges (rows y0..y1) and the rear/front edges (cols x0..x1) and prints the 4 corner
intersections (rear-left, rear-right, front-right, front-left) in px."""
import sys
import numpy as np
from PIL import Image
a = sys.argv[1:]; g = np.asarray(Image.open(a[0]).convert('L')).astype(float); x0, x1, y0, y1 = map(int, a[1:5]); thr = float(a[5]) if len(a) > 5 else 128
H, W = g.shape
def first(v, rev=False):  # sub-pixel crossing of thr from the white side
    idx = range(len(v) - 1, 0, -1) if rev else range(1, len(v))
    for i in idx:
        j = i - 1 if not rev else i
        k = i if not rev else i - 1
        if (v[k] < thr) and (v[j] >= thr): return j + (v[j] - thr) / (v[j] - v[k]) * (1 if not rev else -1)
    return None
L, R, T, B = [], [], [], []
for y in range(y0, y1, 5):
    l = first(g[y]); r = first(g[y], True)
    if l is not None: L.append((y, l))
    if r is not None: R.append((y, r))
for x in range(x0, x1, 5):
    t = first(g[:, x]); b = first(g[:, x], True)
    if t is not None: T.append((x, t))
    if b is not None: B.append((x, b))
def fit(P):  # robust line fit v = a*u + b
    P = np.array(P); a_, b_ = np.polyfit(P[:, 0], P[:, 1], 1)
    for _ in range(3):
        r = P[:, 1] - (a_ * P[:, 0] + b_); keep = np.abs(r) < max(1.0, 2.5 * np.median(np.abs(r)) + 0.3); a_, b_ = np.polyfit(P[keep, 0], P[keep, 1], 1)
    return a_, b_, float(np.median(np.abs(P[:, 1] - (a_ * P[:, 0] + b_))))
fl, fr, ft, fb = fit(L), fit(R), fit(T), fit(B)
def inter(fx, fy):  # fx: x = a*y + b ; fy: y = c*x + d
    a_, b_ = fx[0], fx[1]; c, d = fy[0], fy[1]; y = (c * b_ + d) / (1 - c * a_); return (a_ * y + b_, y)
C = [inter(fl, ft), inter(fr, ft), inter(fr, fb), inter(fl, fb)]
print('left x=%.5f*y+%.2f  right x=%.5f*y+%.2f  rear y=%.5f*x+%.2f  front y=%.5f*x+%.2f' % (fl[0], fl[1], fr[0], fr[1], ft[0], ft[1], fb[0], fb[1]))
print('median residuals', fl[2], fr[2], ft[2], fb[2])
print('corners', ' '.join('%.1f,%.1f' % c for c in C))
import math
print('rear width %.1f front width %.1f left depth %.1f right depth %.1f' % (math.dist(C[0], C[1]), math.dist(C[3], C[2]), math.dist(C[0], C[3]), math.dist(C[1], C[2])))
