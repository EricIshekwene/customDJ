"""Refine a circle centre and print the radial darkness profile around it (jogs, knobs) on a line drawing or render.
usage: python3 -I radial.py <image> cx cy rmax [step_deg]
Refines the centre by fitting the strongest dark ring, then prints mean grey value per radius (px)."""
import sys, math
import numpy as np, cv2
im = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE).astype(float)
cx, cy, rmax = map(float, sys.argv[2:5]); step = float(sys.argv[5]) if len(sys.argv) > 5 else 2
ang = np.radians(np.arange(0, 360, step))
def prof(cx, cy):
    rs = np.arange(0, rmax, 0.5); P = []
    for r in rs:
        xs = cx + r * np.cos(ang); ys = cy + r * np.sin(ang)
        v = cv2.remap(im.astype(np.float32), xs.astype(np.float32).reshape(1, -1), ys.astype(np.float32).reshape(1, -1), cv2.INTER_LINEAR)
        P.append(float(v.mean()))
    return rs, np.array(P)
# refine centre: maximise the contrast (min of profile) of the sharpest ring
best = None
for dx in np.arange(-3, 3.01, 0.5):
    for dy in np.arange(-3, 3.01, 0.5):
        rs, P = prof(cx + dx, cy + dy); s = -np.sort(P)[:3].mean()
        if best is None or s > best[0]: best = (s, dx, dy)
cx += best[1]; cy += best[2]
rs, P = prof(cx, cy)
print('centre', cx, cy)
for r, p in zip(rs, P):
    if p < 200: print(f'{r:6.1f} {p:6.1f}')
