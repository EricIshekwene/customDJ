"""Find the top-panel screw heads on the zZounds top render (scale 6.5513 px/mm, top-face origin at px 0, 225.9).
usage: python3 -I tools/screws.py  -> prints candidate centres in mm"""
import cv2, numpy as np
im = cv2.imread('raw/photos-retailer/zzounds_Pioneer_DJM-A9_Professional_DJ_Mixer-6-_860278-648f8e633143541f4753a57aa6be42c6.jpg')
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); g = cv2.GaussianBlur(g, (5, 5), 1.2)
k, oy = 6.5513, 225.9
cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1, minDist=25, param1=80, param2=16, minRadius=13, maxRadius=21)
out = []
for x, y, r in (cs[0] if cs is not None else []):
    patch = g[int(y - r * 0.6):int(y + r * 0.6), int(x - r * 0.6):int(x + r * 0.6)]
    if patch.size and patch.mean() < 60: out.append((round(x / k, 1), round((y - oy) / k, 1), round(2 * r / k, 2), round(float(patch.mean()), 0)))
for o in sorted(out, key=lambda o: (o[1], o[0])): print(o)
