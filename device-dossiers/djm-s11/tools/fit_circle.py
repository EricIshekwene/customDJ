"""Fit circles in the maker top render near given mm positions (HoughCircles on a local crop) to check knob centres.
usage: python3 -I tools/fit_circle.py <render.png> name:x,y,dia_min,dia_max ..."""
import sys, cv2
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); g = np.array(Image.alpha_composite(bg, im).convert('L'))
K, OX, OY = 6.7154, 150, 233
for s in sys.argv[2:]:
    name, v = s.split(':'); x, y, d0, d1 = map(float, v.split(','))
    R = int(d1 * K); cx, cy = int(OX + x * K), int(OY + y * K)
    crop = cv2.GaussianBlur(g[cy - R:cy + R, cx - R:cx + R], (5, 5), 1.5)
    cs = cv2.HoughCircles(crop, cv2.HOUGH_GRADIENT, dp=1, minDist=5, param1=80, param2=18, minRadius=int(d0 * K / 2), maxRadius=int(d1 * K / 2))
    if cs is None: print(name, 'none'); continue
    c = sorted(cs[0], key=lambda c: (c[0] - R) ** 2 + (c[1] - R) ** 2)[0]
    print('%-14s x %.2f y %.2f dia %.2f' % (name, (cx - R + c[0] - OX) / K, (cy - R + c[1] - OY) / K, 2 * c[2] / K))
