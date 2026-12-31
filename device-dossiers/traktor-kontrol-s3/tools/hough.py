"""Hough circles on a top image, reported in panel mm.
usage: python3 -I hough.py img X0 Y0 X1 Y1 Wmm Dmm rmin_mm rmax_mm [param2] [mindist_mm]"""
import sys, cv2, numpy as np
a = sys.argv; img = cv2.imread(a[1]); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
rmin, rmax = float(a[8]), float(a[9]); p2 = float(a[10]) if len(a) > 10 else 30; md = float(a[11]) if len(a) > 11 else 8
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); g = cv2.GaussianBlur(g, (3, 3), 0.8)
cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=md * sx, param1=80, param2=p2, minRadius=int(rmin * sx), maxRadius=int(rmax * sx + 1))
out = []
if cs is not None:
    for x, y, r in cs[0]:
        out.append(((x - X0) / sx, (y - Y0) / sy, 2 * r / sx))
out.sort(key=lambda t: (round(t[1] / 6), t[0]))
for x, y, dd in out: print('%7.2f %7.2f  dia %5.2f' % (x, y, dd))
