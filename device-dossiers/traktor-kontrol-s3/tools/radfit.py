"""Radial edge fit of round features (jog metal top, jog outer edge, LED ring) with an ellipse, in panel mm.
usage: python3 -I radfit.py img X0 Y0 X1 Y1 Wmm Dmm cx_mm cy_mm r0_mm r1_mm [mode=fall|rise|bright|dark]
For each ray the strongest step in [r0, r1] is taken: fall = bright inside -> dark outside; rise = the reverse."""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
cx, cy, r0, r1 = map(float, a[8:12]); mode = a[12] if len(a) > 12 else 'fall'
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.0)
pcx, pcy = X0 + cx * sx, Y0 + cy * sy
pts = []
rs = np.arange(r0 * sx, r1 * sx, 0.25)
EXCL = [tuple(map(float, e.split(":"))) for e in (a[13].split(",") if len(a) > 13 else [])]
for t in np.linspace(0, 2 * np.pi, 360, endpoint=False):
    if any(lo <= np.degrees(t) <= hi for lo, hi in EXCL): continue
    xs = pcx + rs * np.cos(t); ys = pcy + rs * np.sin(t)
    v = cv2.remap(g, xs.astype(np.float32).reshape(1, -1), ys.astype(np.float32).reshape(1, -1), cv2.INTER_LINEAR)[0]
    dv = np.gradient(v)
    if mode == 'fall': i = np.argmin(dv)
    elif mode == 'rise': i = np.argmax(dv)
    elif mode == 'bright': i = np.argmax(v)
    else: i = np.argmin(v)
    if abs(dv[i]) < 1.5 and mode in ('fall', 'rise'): continue
    pts.append((xs[i], ys[i]))
pts = np.array(pts, np.float32)
(ex, ey), (A, B), ang = cv2.fitEllipse(pts)
# robust: drop outliers > 2 px from the ellipse radius and refit
r = np.hypot(pts[:, 0] - ex, pts[:, 1] - ey); med = np.median(r); keep = np.abs(r - med) < 2.5
(ex, ey), (A, B), ang = cv2.fitEllipse(pts[keep])
# axis-aligned extents of the fitted ellipse
th = np.deg2rad(ang); a2, b2 = A / 2, B / 2
hw = np.sqrt((a2 * np.cos(th)) ** 2 + (b2 * np.sin(th)) ** 2); hh = np.sqrt((a2 * np.sin(th)) ** 2 + (b2 * np.cos(th)) ** 2)
print('centre %.2f %.2f mm  dia x %.2f  y %.2f mm (x/y %.4f)  pts %d/%d' % ((ex - X0) / sx, (ey - Y0) / sy, 2 * hw / sx, 2 * hh / sy, (hw / sx) / (hh / sy), keep.sum(), len(pts)))
