"""Fit circles in the zZounds top render near given mm positions (HoughCircles on a local crop) to check centres.
Render frame: 12.5265 px/mm from the 245 mm width (3069 px), rear plate edge at y 55 px.
usage: python3 -I tools/fit_circle.py name:x,y,dia_min,dia_max ..."""
import sys, cv2
import numpy as np
IMG = 'raw/photos-retailer/zzounds_DJM-S5_prm_top_220330_848370-f9ef712b8ec3ae56c50ead8d24fecf2a.jpg'
g = cv2.cvtColor(cv2.imread(IMG), cv2.COLOR_BGR2GRAY)
K, OX, OY = 3069 / 245.0, 0.0, 55.0
for s in sys.argv[1:]:
    name, v = s.split(':'); x, y, d0, d1 = map(float, v.split(','))
    R = int(d1 * K * 0.75); cx, cy = int(OX + x * K), int(OY + y * K)
    crop = cv2.GaussianBlur(g[cy - R:cy + R, cx - R:cx + R], (5, 5), 1.5)
    cs = cv2.HoughCircles(crop, cv2.HOUGH_GRADIENT, dp=1, minDist=5, param1=70, param2=20, minRadius=int(d0 * K / 2), maxRadius=int(d1 * K / 2))
    if cs is None: print(name, 'none'); continue
    c = sorted(cs[0], key=lambda c: (c[0] - R) ** 2 + (c[1] - R) ** 2)[0]
    print('%-12s x %.2f y %.2f dia %.2f   (drawing %.2f %.2f)' % (name, (cx - R + c[0] - OX) / K, (cy - R + c[1] - OY) / K, 2 * c[2] / K, x, y))
