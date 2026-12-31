"""Fit a circle to a dark gap ring: along rays from a guess centre take the centroid of pixels darker than thr between r0 and r1.
usage: python3 -I gapfit.py <img> cx cy r0 r1 thr [bright]   (bright: centroid of pixels brighter than thr instead)"""
import sys, numpy as np
from PIL import Image
f = sys.argv[1]; cx, cy, r0, r1, thr = map(float, sys.argv[2:7]); bright = len(sys.argv) > 7
g = np.asarray(Image.open(f).convert('RGB')).astype(float).mean(axis=2)
pts = []
for a in np.arange(0, 360, 0.5):
    t = np.radians(a); rs = np.arange(r0, r1, 0.25)
    v = g[np.round(cy + rs * np.sin(t)).astype(int), np.round(cx + rs * np.cos(t)).astype(int)]
    m = (v > thr) if bright else (v < thr)
    if m.sum() < 4: continue
    r = (rs[m]).mean(); pts.append((cx + r * np.cos(t), cy + r * np.sin(t), m.sum() * 0.25))
P = np.array(pts); x, y = P[:, 0], P[:, 1]
for it in range(5):
    A = np.c_[2 * x, 2 * y, np.ones(len(x))]; c = np.linalg.lstsq(A, x ** 2 + y ** 2, rcond=None)[0]
    R = np.sqrt(c[2] + c[0] ** 2 + c[1] ** 2); res = np.hypot(x - c[0], y - c[1]) - R
    k = np.abs(res) < max(0.4, 2.5 * np.median(np.abs(res))); x, y = x[k], y[k]
print(f'centre ({c[0]:.2f}, {c[1]:.2f}) r {R:.2f}  rms {res[k].std():.2f}  n {len(x)} of {len(P)}  mean width {P[:, 2].mean():.2f}')
