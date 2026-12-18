"""Find top-plate screws in the GC orthographic top render by template matching. usage: python3 -I tools/screws.py img x0 y0 pxpermm tx ty r"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE).astype(np.float32); x0, y0, k = map(float, sys.argv[2:5]); tx, ty, r = map(int, sys.argv[5:8])
t = im[ty - r:ty + r, tx - r:tx + r]
res = cv2.matchTemplate(im, t, cv2.TM_CCOEFF_NORMED); pts = []
ys, xs = np.where(res > float(sys.argv[8]) if len(sys.argv) > 8 else res > 0.55)
for y, x in sorted(zip(ys, xs), key=lambda p: -res[p[0], p[1]]):
    if all((x - a) ** 2 + (y - b) ** 2 > (2 * r) ** 2 for a, b, s in pts): pts.append((x, y, res[y, x]))
for x, y, s in sorted(pts, key=lambda p: (p[1] // 40, p[0])): print(f'{(x + r - x0) / k:7.2f} {(y + r - y0) / k:7.2f}  score {s:.2f}')
