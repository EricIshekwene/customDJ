"""HoughCircles on a rectified image (k px/mm, pad mm). Prints circles in panel mm.
usage: python3 -I hough.py <rect.png> <k> <pad> <rmin_mm> <rmax_mm> [param2=30] [mindist_mm=8] [x0 y0 x1 y1 mm]"""
import sys, json
import numpy as np, cv2
a = sys.argv[1:]; img = cv2.imread(a[0]); k, pad = float(a[1]), float(a[2]); r0, r1 = float(a[3]), float(a[4])
p2 = float(a[5]) if len(a) > 5 else 30; md = float(a[6]) if len(a) > 6 else 8
roi = list(map(float, a[7:11])) if len(a) > 10 else None
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); g = cv2.GaussianBlur(g, (5, 5), 1.2)
ox = oy = 0
if roi:
    X0, Y0, X1, Y1 = [int((v + pad) * k) for v in roi]; g = g[Y0:Y1, X0:X1]; ox, oy = X0, Y0
cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=md * k, param1=80, param2=p2, minRadius=int(r0 * k), maxRadius=int(r1 * k))
out = []
if cs is not None:
    for x, y, r in cs[0]: out.append([round(float(x + ox) / k - pad, 2), round(float(y + oy) / k - pad, 2), round(2 * float(r) / k, 2)])
out.sort(key=lambda c: (round(c[1] / 10), c[0]))
for c in out: print(c)
