"""Find the top-plate screw heads in a top photo resampled to the panel mm frame (mm_images.py output):
Hough circle fit in a 16 mm window around each rough position. usage: python3 -I screws.py <mm image> [px_per_mm=4]"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); s = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
guess = [(7.3, 6.5), (183.4, 6.5), (360.3, 6.5), (7.3, 140), (360.3, 140), (7.3, 271), (360.3, 271), (7.3, 403.5), (183.4, 403.5), (360.3, 403.5)]
for gx, gy in guess:
    x0, y0 = max(0, int((gx - 8) * s)), max(0, int((gy - 8) * s)); sub = cv2.resize(g[y0:y0 + int(16 * s), x0:x0 + int(16 * s)], None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    sub = cv2.GaussianBlur(sub, (5, 5), 1.5); k = s * 4
    c = cv2.HoughCircles(sub, cv2.HOUGH_GRADIENT, 1.2, 20, param1=80, param2=20, minRadius=int(2.6 * k), maxRadius=int(3.6 * k))
    if c is None: print(gx, gy, 'none'); continue
    cx, cy, r = c[0][0]; print(f'{gx:6.1f} {gy:6.1f} -> {x0 / s + cx / k:7.2f} {y0 / s + cy / k:7.2f}  dia {2 * r / k:.2f} mm')
