"""Hough circles on the rectified top. usage: python3 -I hough.py <rect.png> rmin_mm rmax_mm [S] [m] [param2] [out.jpg] [region x0,y0,x1,y1]"""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]); r0, r1 = float(a[1]), float(a[2]); S = float(a[3]) if len(a) > 3 else 5; m = float(a[4]) if len(a) > 4 else 6
p2 = float(a[5]) if len(a) > 5 else 30
g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (5, 5), 1.5)
cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=r0 * S * 1.6, param1=80, param2=p2, minRadius=int(r0 * S), maxRadius=int(r1 * S))
out = im.copy(); rows = []
reg = list(map(float, a[7].split(','))) if len(a) > 7 else None
if cs is not None:
    for x, y, r in cs[0]:
        X, Y, R = x / S - m, y / S - m, r / S
        if reg and not (reg[0] <= X <= reg[2] and reg[1] <= Y <= reg[3]): continue
        rows.append((round(Y, 1), round(X, 1), round(2 * R, 2))); cv2.circle(out, (int(x), int(y)), int(r), (255, 0, 255), 2)
for r in sorted(rows): print('y %6.1f x %6.1f dia %5.2f' % r)
if len(a) > 6: cv2.imwrite(a[6], cv2.resize(out, None, fx=0.47, fy=0.47))
