"""List closed outlines of the cleaned drawing (clean_p6.py output) in panel mm: bounding box, centre, and a circle fit.
usage: python3 -I contours.py <clean.png> <px_per_mm> x0 y0 x1 y1 [min_mm]"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); s = float(sys.argv[2]); x0, y0, x1, y1 = map(float, sys.argv[3:7]); mn = float(sys.argv[7]) if len(sys.argv) > 7 else 2.0
X0, Y0 = int(x0 * s), int(y0 * s); sub = im[Y0:int(y1 * s), X0:int(x1 * s)]
b = (sub < 160).astype(np.uint8) * 255
cs, hier = cv2.findContours(b, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
rows = []
for i, c in enumerate(cs):
    x, y, w, h = cv2.boundingRect(c)
    if max(w, h) < mn * s: continue
    hole = hier[0][i][3] >= 0
    (cx, cy), r = cv2.minEnclosingCircle(c); area = cv2.contourArea(c)
    rows.append(((y + h / 2) / s + y0, (x + w / 2) / s + x0, w / s, h / s, 'in ' if hole else 'out', area / (s * s), r / s))
for cy, cx, w, h, k, a, r in sorted(rows):
    print(f'{cx:7.2f} {cy:7.2f}  {w:6.2f} x {h:6.2f}  {k}  area {a:8.1f}  r {r:6.2f}  fill {a / (w * h):.2f}')
