"""Closed shapes in the mm-rendered vector drawing (render_mm.py output).
usage: python3 -I contours.py <vec10.png> <x0> <y0> <x1> <y1> [min_mm=3] [ppm=10] [margin=20]
Prints the bounding box (mm) of every closed white region inside the window, innermost first is not guaranteed."""
import sys, cv2, numpy as np
img = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
x0, y0, x1, y1 = map(float, sys.argv[2:6])
mn = float(sys.argv[6]) if len(sys.argv) > 6 else 3
ppm = float(sys.argv[7]) if len(sys.argv) > 7 else 10
M = float(sys.argv[8]) if len(sys.argv) > 8 else 20
px = lambda v: int(round((v + M) * ppm))
sub = img[px(y0):px(y1), px(x0):px(x1)]
_, bw = cv2.threshold(sub, 200, 255, cv2.THRESH_BINARY)  # white regions
n, lab, st, cen = cv2.connectedComponentsWithStats(bw, connectivity=4)
rows = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if w / ppm < mn and h / ppm < mn: continue
    if x == 0 or y == 0 or x + w >= sub.shape[1] or y + h >= sub.shape[0]: continue
    bx0 = x / ppm - M + x0 + M - M; 
    X0 = (x + px(x0)) / ppm - M; Y0 = (y + px(y0)) / ppm - M
    rows.append((round(Y0, 2), round(X0, 2), round(w / ppm, 2), round(h / ppm, 2), round(X0 + w / ppm / 2, 2), round(Y0 + h / ppm / 2, 2), round(a / (w * h), 2)))
for r in sorted(rows):
    print(f'y0 {r[0]:7.2f} x0 {r[1]:7.2f}  w {r[2]:6.2f} d {r[3]:6.2f}  c ({r[4]:7.2f},{r[5]:7.2f}) fill {r[6]}')
