"""(adapted from the sl-1200mk7 helper) Fit a circle to a bright (or dark) ring: per angle, find the radius of the max (or min) in a radial window, then least squares.
usage: python3 -I ringfit.py <image> cx cy rmin rmax [bright|dark|edge_out] [angle ranges a0:a1,...]"""
import sys, math, numpy as np
from PIL import Image
a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('L')).astype(float)
cx, cy, r0, r1 = map(float, a[1:5]); mode = a[5] if len(a) > 5 else 'bright'
rngs = [tuple(map(float, s.split(':'))) for s in a[6].split(',')] if len(a) > 6 else [(0, 360)]
pts = []
rs = np.arange(r0, r1, 0.25)
for A0, A1 in rngs:
    for t in np.arange(A0, A1, 1.0):
        tt = math.radians(t); xs = cx + rs * math.cos(tt); ys = cy + rs * math.sin(tt)
        if xs.min() < 1 or ys.min() < 1 or xs.max() > im.shape[1] - 2 or ys.max() > im.shape[0] - 2: continue
        # bilinear
        x0 = xs.astype(int); y0 = ys.astype(int); fx = xs - x0; fy = ys - y0
        v = im[y0, x0] * (1 - fx) * (1 - fy) + im[y0, x0 + 1] * fx * (1 - fy) + im[y0 + 1, x0] * (1 - fx) * fy + im[y0 + 1, x0 + 1] * fx * fy
        if mode == 'bright': i = int(np.argmax(v))
        elif mode == 'dark': i = int(np.argmin(v))
        else: g = np.diff(v); i = int(np.argmin(g))  # strongest bright->dark going outward
        pts.append((xs[i], ys[i]))
P = np.array(pts)
for it in range(3):
    A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1)
    sol = np.linalg.lstsq(A, b, rcond=None)[0]; xc, yc = sol[0], sol[1]; R = math.sqrt(sol[2] + xc ** 2 + yc ** 2)
    res = np.hypot(P[:, 0] - xc, P[:, 1] - yc) - R; keep = np.abs(res) < max(1.0, 2.5 * np.std(res)); P = P[keep]
print(f'centre {xc:.2f} {yc:.2f}  R {R:.2f} px  points {len(P)}  rms {np.std(res[keep]):.2f}')
