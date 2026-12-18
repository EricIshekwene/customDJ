"""Hough circles on a top image, reported in panel mm.
usage: python3 -I hough.py <image> <px_per_mm> <ox,oy> <rmin_mm> <rmax_mm> [param2] [x0,y0,x1,y1 mm crop]"""
import sys, cv2, numpy as np
img = cv2.imread(sys.argv[1]); k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(','))
rmin, rmax = float(sys.argv[4]), float(sys.argv[5]); p2 = float(sys.argv[6]) if len(sys.argv) > 6 else 30
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); g = cv2.GaussianBlur(g, (5, 5), 1.2)
x0 = y0 = 0; 
if len(sys.argv) > 7:
    a, b, c, d = map(float, sys.argv[7].split(',')); x0, y0 = int(ox + a * k), int(oy + b * k); g = g[y0:int(oy + d * k), x0:int(ox + c * k)]
cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=rmin * k * 1.5, param1=80, param2=p2, minRadius=int(rmin * k), maxRadius=int(rmax * k))
out = []
if cs is not None:
    for x, y, r in cs[0]:
        out.append(((x + x0 - ox) / k, (y + y0 - oy) / k, 2 * r / k))
for x, y, dd in sorted(out, key=lambda t: (round(t[1] / 5), t[0])): print(f'{x:7.2f} {y:7.2f}  dia {dd:6.2f}')
