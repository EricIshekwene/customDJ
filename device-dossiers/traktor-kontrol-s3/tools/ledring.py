"""Fit a circle to the lit blue LED ring of each jog (panel level) and to the metal top's outer edge.
usage: python3 -I ledring.py img X0 Y0 X1 Y1 Wmm Dmm"""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]).astype(np.float32); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
B, G, R = img[..., 0], img[..., 1], img[..., 2]
blue = (B > 150) & (B - R > 60) & (G > 60)
def fit(xs, ys):
    A = np.c_[2 * xs, 2 * ys, np.ones_like(xs)]; b = xs ** 2 + ys ** 2
    (cx, cy, c), *_ = np.linalg.lstsq(A, b, rcond=None); r = np.sqrt(c + cx ** 2 + cy ** 2); return cx, cy, r
for name, (mx0, mx1) in (('left', (5, 180)), ('right', (365, 540))):
    x0, x1 = int(X0 + mx0 * sx), int(X0 + mx1 * sx); y0, y1 = int(Y0 + 25 * sy), int(Y0 + 200 * sy)
    m = blue[y0:y1, x0:x1]; ys, xs = np.nonzero(m)
    xs = xs + x0; ys = ys + y0
    cx, cy, r = fit(xs.astype(float), ys.astype(float))
    d = np.hypot(xs - cx, ys - cy)
    # inner / outer radius of the ring band: 5th and 95th percentile
    ri, ro = np.percentile(d, 5), np.percentile(d, 95)
    print(name, 'LED ring centre %.2f %.2f mm  mid dia %.2f  band %.2f-%.2f mm  n=%d' % ((cx - X0) / sx, (cy - Y0) / sy, 2 * r / sx, 2 * ri / sx, 2 * ro / sx, len(xs)))
