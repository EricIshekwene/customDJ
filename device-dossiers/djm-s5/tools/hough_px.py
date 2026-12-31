"""Find the circle nearest to each predicted pixel point in an image (HoughCircles on a local crop).
usage: python3 -I tools/hough_px.py <image> rmin rmax x,y [x,y ...]   (prints refined x,y and radius)"""
import sys, cv2
import numpy as np
im = cv2.imread(sys.argv[1]); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); r0, r1 = int(sys.argv[2]), int(sys.argv[3])
for s in sys.argv[4:]:
    x, y = map(float, s.split(',')); R = r1 * 2 + 6; cx, cy = int(x), int(y)
    crop = cv2.GaussianBlur(g[cy - R:cy + R, cx - R:cx + R], (3, 3), 1.0)
    cs = cv2.HoughCircles(crop, cv2.HOUGH_GRADIENT, dp=1, minDist=3, param1=60, param2=12, minRadius=r0, maxRadius=r1)
    if cs is None: print(s, 'none'); continue
    c = sorted(cs[0], key=lambda c: (c[0] - R) ** 2 + (c[1] - R) ** 2)[0]
    print('%s -> %.1f,%.1f r %.1f' % (s, cx - R + c[0], cy - R + c[1], c[2]))
