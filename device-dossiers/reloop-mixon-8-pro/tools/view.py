"""Crop a mm window from a render_mm.py image and draw a labelled grid (private scratch view).
usage: python3 -I view.py <img> <x0> <y0> <x1> <y1> <out.png> [grid_mm=10] [ppm=10] [margin=20] [maxw=1500]"""
import sys, cv2
img = cv2.imread(sys.argv[1])
x0, y0, x1, y1 = map(float, sys.argv[2:6]); out = sys.argv[6]
g = float(sys.argv[7]) if len(sys.argv) > 7 else 10
ppm = float(sys.argv[8]) if len(sys.argv) > 8 else 10
M = float(sys.argv[9]) if len(sys.argv) > 9 else 20
maxw = int(sys.argv[10]) if len(sys.argv) > 10 else 1500
px = lambda v: int(round((v + M) * ppm))
sub = img[px(y0):px(y1), px(x0):px(x1)].copy()
f = min(1.0, maxw / sub.shape[1]); sub = cv2.resize(sub, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
k = ppm * f
import math
v = math.ceil(x0 / g) * g
while v <= x1:
    X = int((v - x0) * k); cv2.line(sub, (X, 0), (X, sub.shape[0]), (0, 160, 255) if v % (5 * g) else (0, 0, 255), 1)
    cv2.putText(sub, f'{v:g}', (X + 2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 255), 1); v += g
v = math.ceil(y0 / g) * g
while v <= y1:
    Y = int((v - y0) * k); cv2.line(sub, (0, Y), (sub.shape[1], Y), (0, 160, 255) if v % (5 * g) else (0, 0, 255), 1)
    cv2.putText(sub, f'{v:g}', (2, Y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 255), 1); v += g
cv2.imwrite(out, sub); print(out, sub.shape)
