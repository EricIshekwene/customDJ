"""Find the top-panel screw heads on the maker top render, DJ City AU copy (scale 5.4102 px/mm, top-face origin at px 147.5, 196.8;
the zZounds copy first used, at 6.5513 px/mm, was removed 2026-12-18 as fetched past a block).
usage: python3 -I tools/screws.py  -> prints candidate centres in mm"""
import cv2, numpy as np
im = cv2.imread('raw/photos-retailer/djcityau_Pioneer-DJ-DJM-A9-DJ-Mixer-4-Channel00019.jpg')
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); g = cv2.GaussianBlur(g, (5, 5), 1.2)
k, ox, oy = 5.4102, 147.5, 196.8
cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=21, param1=80, param2=16, minRadius=11, maxRadius=17)
out = []
for x, y, r in (cs[0] if cs is not None else []):
    patch = g[int(y - r * 0.6):int(y + r * 0.6), int(x - r * 0.6):int(x + r * 0.6)]
    if patch.size and patch.mean() < 60: out.append((round((x - ox) / k, 1), round((y - oy) / k, 1), round(2 * r / k, 2), round(float(patch.mean()), 0)))
for o in sorted(out, key=lambda o: (o[1], o[0])): print(o)
