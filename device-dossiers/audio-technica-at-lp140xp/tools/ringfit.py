"""Fit a circle (and an axis-aligned ellipse) to a ring edge: along rays from a guess centre, find the first place going outward
where brightness falls below thr between r0 and r1. usage: python3 -I ringfit.py <img> cx cy r0 r1 thr [skip_a0 skip_a1 ...]"""
import sys, numpy as np
from PIL import Image
f = sys.argv[1]; cx, cy, r0, r1, thr = map(float, sys.argv[2:7]); skips = list(map(float, sys.argv[7:]))
g = np.asarray(Image.open(f).convert('RGB')).astype(float).mean(axis=2)
pts = []
for a in np.arange(0, 360, 1.0):
    if any(skips[i] <= a <= skips[i + 1] for i in range(0, len(skips), 2)): continue
    t = np.radians(a); rs = np.arange(r0, r1, 0.25)
    v = g[(cy + rs * np.sin(t)).astype(int), (cx + rs * np.cos(t)).astype(int)]
    below = np.where(v < thr)[0]              # first drop below thr going outward (edge of a bright ring onto a dark gap)
    if len(below) == 0 or below[0] == 0: continue
    i = below[0] - 1
    r = rs[i] + (v[i] - thr) / (v[i] - v[i + 1]) * 0.25
    pts.append((cx + r * np.cos(t), cy + r * np.sin(t)))
P = np.array(pts); x, y = P[:, 0], P[:, 1]
for it in range(4):  # least squares with outlier rejection (> 2.5 x median abs residual)
    A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x ** 2 + y ** 2; c = np.linalg.lstsq(A, b, rcond=None)[0]
    R = np.sqrt(c[2] + c[0] ** 2 + c[1] ** 2); res = np.hypot(x - c[0], y - c[1]) - R
    keep = np.abs(res) < max(0.5, 2.5 * np.median(np.abs(res))); x, y = x[keep], y[keep]
A = np.c_[2 * x, 2 * y, np.ones(len(x))]; b = x ** 2 + y ** 2; c = np.linalg.lstsq(A, b, rcond=None)[0]
R = np.sqrt(c[2] + c[0] ** 2 + c[1] ** 2); res = np.hypot(x - c[0], y - c[1]) - R
print(f'circle centre ({c[0]:.2f}, {c[1]:.2f}) r {R:.2f}  rms {res.std():.2f}  n {len(x)}')
A = np.c_[x ** 2, y ** 2, x, y]; s = np.linalg.lstsq(A, np.ones(len(x)), rcond=None)[0]
xc, yc = -s[2] / (2 * s[0]), -s[3] / (2 * s[1]); k = 1 + s[0] * xc ** 2 + s[1] * yc ** 2
print(f'ellipse centre ({xc:.2f}, {yc:.2f}) rx {np.sqrt(k / s[0]):.2f} ry {np.sqrt(k / s[1]):.2f}')
