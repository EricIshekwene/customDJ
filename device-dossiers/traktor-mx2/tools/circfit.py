"""Fit circles to edge points between two radii around a guess centre (mm). Edge = strongest radial gradient of given sign."""
import sys, numpy as np, cv2
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
g = cv2.GaussianBlur(np.array(Image.open(sys.argv[1]).convert('L')).astype(np.float32), (5, 5), 1.2)
cx, cy, r0, r1, sign = map(float, sys.argv[2:7])
pts = []
for a in np.radians(np.arange(0, 360, 1.0)):
    rs = np.arange(r0, r1, 0.05)
    xs = X0 + (cx + rs * np.cos(a)) * S; ys = Y0 + (cy + rs * np.sin(a)) * S
    v = g[ys.astype(int), xs.astype(int)]
    dv = np.diff(v) * sign
    i = int(np.argmax(dv))
    if dv[i] > 4: pts.append((cx + rs[i] * np.cos(a), cy + rs[i] * np.sin(a)))
P = np.array(pts)
A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1)
for it in range(3):
    sol, *_ = np.linalg.lstsq(A, b, rcond=None)
    xc, yc = sol[0], sol[1]; r = np.sqrt(sol[2] + xc ** 2 + yc ** 2)
    res = np.abs(np.hypot(P[:, 0] - xc, P[:, 1] - yc) - r)
    keep = res < max(0.3, 2.5 * np.median(res)); A, b, P = A[keep], b[keep], P[keep]
print('centre %.2f %.2f  r %.2f  dia %.2f  n %d  rms %.3f' % (xc, yc, r, 2 * r, len(P), np.sqrt((res[keep] ** 2).mean())))
