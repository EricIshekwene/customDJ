"""Radial profile (median over angles) around a centre in a rectified image.  usage: python3 -I radprof.py <rect.png> k pad cx cy rmax [a0 a1 deg]"""
import sys, math
import numpy as np, cv2
a = sys.argv[1:]; img = cv2.imread(a[0]).astype(float); k, pad = float(a[1]), float(a[2]); cx, cy, rmax = map(float, a[3:6])
a0, a1 = (float(a[6]), float(a[7])) if len(a) > 7 else (0, 360)
ts = np.radians(np.arange(a0, a1, 1.0)); out = []
for r in np.arange(0, rmax, 0.5):
    X = ((cx + r * np.cos(ts)) + pad) * k; Y = ((cy + r * np.sin(ts)) + pad) * k
    v = img[np.clip(Y.astype(int), 0, img.shape[0] - 1), np.clip(X.astype(int), 0, img.shape[1] - 1)]
    m = np.median(v, 0); out.append((r, m))
for r, m in out: print('%5.1f  %s' % (2 * r, ' '.join('%3d' % c for c in m[::-1])))
