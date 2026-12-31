"""Like radial.py, but prints only the dark rings (local minima of the radial profile) with radius in px and mm.
usage: python3 -I radial_min.py <image> cx cy rmax px_per_mm [thr]"""
import sys, subprocess, os
import numpy as np, cv2
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE).astype(np.float32)
cx, cy, rmax, k = map(float, sys.argv[2:6]); thr = float(sys.argv[6]) if len(sys.argv) > 6 else 150
ang = np.radians(np.arange(0, 360, 1.0))
def prof(cx, cy):
    rs = np.arange(0, rmax, 0.5); P = []
    for r in rs:
        xs = (cx + r * np.cos(ang)).astype(np.float32).reshape(1, -1); ys = (cy + r * np.sin(ang)).astype(np.float32).reshape(1, -1)
        P.append(float(cv2.remap(im, xs, ys, cv2.INTER_LINEAR).mean()))
    return rs, np.array(P)
best = None
for dx in np.arange(-3, 3.01, 0.5):
    for dy in np.arange(-3, 3.01, 0.5):
        rs, P = prof(cx + dx, cy + dy); s = -np.sort(P[rs > 5])[:3].mean()
        if best is None or s > best[0]: best = (s, dx, dy)
cx += best[1]; cy += best[2]; rs, P = prof(cx, cy)
print(f'centre {cx:.1f} {cy:.1f}')
for i in range(1, len(P) - 1):
    if P[i] < thr and P[i] <= P[i - 1] and P[i] <= P[i + 1]: print(f'  r {rs[i]:6.1f} px  dia {2 * rs[i] / k:6.2f} mm  grey {P[i]:5.0f}')
