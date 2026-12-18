"""Fit ellipses to the bright jog metal tops (and the dark jog outline) to check x/y scale.
usage: python3 -I jogfit.py img X0 Y0 X1 Y1 Wmm Dmm"""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
for name, xr in (('left', (0, 181)), ('right', (363, 544))):
    x0, x1 = int(X0 + xr[0] * sx), int(X0 + xr[1] * sx); y0, y1 = int(Y0 + 30 * sy), int(Y0 + 230 * sy)
    sub = g[y0:y1, x0:x1]
    # edge points of the metal top: strong gradient; use Canny then keep points at radius band around the brightest disc centre
    m = (sub > 120).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    comp = (lab == k).astype(np.uint8)
    comp = cv2.morphologyEx(comp, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    cnts, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cnts, key=cv2.contourArea)
    (cx, cy), (ax1, ax2), ang = cv2.fitEllipse(c)
    hull = cv2.convexHull(c)
    xs, ys = hull[:, 0, 0], hull[:, 0, 1]
    print(name, 'centre mm %.2f %.2f' % ((cx + x0 - X0) / sx, (cy + y0 - Y0) / sy), 'axes px %.1f %.1f ang %.1f' % (ax1, ax2, ang),
          'bbox w %.1f h %.1f px -> %.2f x %.2f mm (isotropic sx) ratio %.4f' % (xs.max() - xs.min(), ys.max() - ys.min(), (xs.max() - xs.min()) / sx, (ys.max() - ys.min()) / sx, (xs.max() - xs.min()) / (ys.max() - ys.min())))
