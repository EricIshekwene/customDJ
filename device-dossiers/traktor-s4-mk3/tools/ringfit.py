"""Fit circles to radial edges around a centre guess in a rectified image (k px/mm, pad mm).
usage: python3 -I ringfit.py <rect.png> <k> <pad> cx cy rmin rmax [sign=-1] [n=360] [skip_a0,skip_a1 ...deg]
sign -1: bright inside -> dark outside (strongest falling edge going outward); +1: rising edge.
Prints centre, diameter, rms (mm)."""
import sys, math
import numpy as np, cv2
a = sys.argv[1:]; g = cv2.cvtColor(cv2.imread(a[0]), cv2.COLOR_BGR2GRAY).astype(float); g = cv2.GaussianBlur(g, (3, 3), 0.8)
k, pad = float(a[1]), float(a[2]); cx, cy, r0, r1 = map(float, a[3:7]); sg = float(a[7]) if len(a) > 7 else -1; n = int(a[8]) if len(a) > 8 else 360
skips = [tuple(map(float, s.split(','))) for s in a[9:]]
def samp(X, Y):  # vectorised bilinear sampling, X/Y in mm
    u = (np.asarray(X) + pad) * k; v = (np.asarray(Y) + pad) * k; u0 = np.floor(u).astype(int); v0 = np.floor(v).astype(int); fu = u - u0; fv = v - v0
    u0 = np.clip(u0, 0, g.shape[1] - 2); v0 = np.clip(v0, 0, g.shape[0] - 2)
    return g[v0, u0] * (1 - fu) * (1 - fv) + g[v0, u0 + 1] * fu * (1 - fv) + g[v0 + 1, u0] * (1 - fu) * fv + g[v0 + 1, u0 + 1] * fu * fv
pts = []
for i in range(n):
    t = 2 * math.pi * i / n; deg = math.degrees(t)
    if any(s0 <= deg <= s1 for s0, s1 in skips): continue
    rs = np.arange(r0, r1, 0.25 / k); v = samp(cx + rs * math.cos(t), cy + rs * math.sin(t))
    dv = np.gradient(v) * sg; j = int(np.argmax(dv))
    if dv[j] < float(__import__("os").environ.get("RF_MIN", "8")): continue
    pts.append((cx + rs[j] * math.cos(t), cy + rs[j] * math.sin(t)))
P = np.array(pts)
def fit(P):
    A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1); x, y, c = np.linalg.lstsq(A, b, rcond=None)[0]; return x, y, math.sqrt(c + x * x + y * y)
keep = np.ones(len(P), bool)
for _ in range(6):
    x, y, r = fit(P[keep]); res = np.abs(np.hypot(P[:, 0] - x, P[:, 1] - y) - r); keep = res < max(0.25, 3 * np.median(res[keep]))
print('centre %.2f %.2f  dia %.2f  rms %.2f  pts %d/%d' % (x, y, 2 * r, float(np.sqrt(np.mean(res[keep] ** 2))), keep.sum(), len(P)))
