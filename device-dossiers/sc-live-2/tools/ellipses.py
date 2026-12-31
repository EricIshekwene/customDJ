"""Fit axis-aligned ellipses to the round parts of the page-28 drawing (panel mm, scale as in vec_shapes.py).
Used to read the screen-pod tilt: a round key on the tilted pod is drawn d/w = cos(tilt).
usage: python3 -I tools/ellipses.py <pdf> [y_max_mm=75]"""
import sys
import numpy as np, pymupdf as fitz
SY = 391.2 / (410.22 - 106.50); SX = SY * 1.00566; X0, Y0 = 41.22, 150.78
ymax = float(sys.argv[2]) if len(sys.argv) > 2 else 75.0
for dr in fitz.open(sys.argv[1])[27].get_drawings():
    R = dr['rect']; its = dr['items']
    if not (R.y0 > 100 and (R.y1 - Y0) * SY < ymax and len(its) >= 8 and R.width > 4 and abs(R.width - R.height) < 0.25 * R.width): continue
    pts = np.array([[(q.x - X0) * SX, (q.y - Y0) * SY] for it in its for q in it[1:] if hasattr(q, 'x')])
    m = pts.mean(0); x, y = (pts - m).T
    A, B, C, D = np.linalg.lstsq(np.c_[x * x, y * y, x, y], np.ones(len(x)), rcond=None)[0]
    if A <= 0 or B <= 0: continue
    cx, cy = -C / (2 * A), -D / (2 * B); F = 1 + C * C / (4 * A) + D * D / (4 * B); rx, ry = np.sqrt(F / A), np.sqrt(F / B)
    res = np.abs(np.hypot((x - cx) / rx, (y - cy) / ry) - 1).max()
    if res < 0.04 and (m[1] + cy < 0 or m[0] + cx > 400):
        print(f'{m[0] + cx:7.2f} {m[1] + cy:7.2f}  w {2 * rx:6.2f} d {2 * ry:6.2f}  d/w {ry / rx:.4f}  tilt {np.degrees(np.arccos(min(1, ry / rx))):5.1f}  res {res:.3f}')
