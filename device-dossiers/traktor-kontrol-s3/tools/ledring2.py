"""Iterative circle fit to the blue LED ring pixels in an annulus (panel mm).
usage: python3 -I ledring2.py img X0 Y0 X1 Y1 Wmm Dmm cx cy r0 r1"""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]).astype(np.float32); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
cx, cy, r0, r1 = map(float, a[8:12])
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
B, G, R = img[..., 0], img[..., 1], img[..., 2]
blue = (B > 170) & (B - R > 80)
ys, xs = np.nonzero(blue); X = (xs - X0) / sx; Y = (ys - Y0) / sy
for it in range(6):
    d = np.hypot(X - cx, Y - cy); k = (d > r0) & (d < r1)
    x, y = X[k], Y[k]
    A = np.c_[2 * x, 2 * y, np.ones_like(x)]; b = x ** 2 + y ** 2
    (cx, cy, c), *_ = np.linalg.lstsq(A, b, rcond=None); r = np.sqrt(c + cx ** 2 + cy ** 2)
d = np.hypot(x - cx, y - cy)
ang = np.degrees(np.arctan2(y - cy, x - cx))
print('centre %.2f %.2f  r %.2f  band dia %.2f-%.2f (p2/p98)  n %d  angles %s' % (cx, cy, r, 2 * np.percentile(d, 2), 2 * np.percentile(d, 98), len(x),
      np.histogram(ang, bins=12, range=(-180, 180))[0].tolist()))
