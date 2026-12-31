"""Hough circles on an orthographic top render, reported in mm. usage: python3 -I tools/hough.py img x0px y0px pxpermm minr_mm maxr_mm [param2]"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); x0, y0, k = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
r0, r1 = float(sys.argv[5]), float(sys.argv[6]); p2 = float(sys.argv[7]) if len(sys.argv) > 7 else 30
g = cv2.GaussianBlur(im, (5, 5), 1.5)
c = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=int(8 * k), param1=80, param2=p2, minRadius=int(r0 * k), maxRadius=int(r1 * k))
if c is not None:
    for x, y, r in sorted(c[0], key=lambda t: (round(t[1] / (6 * k)), t[0])): print(f'{(x - x0) / k:7.2f} {(y - y0) / k:7.2f}  dia {2 * r / k:5.2f}')
