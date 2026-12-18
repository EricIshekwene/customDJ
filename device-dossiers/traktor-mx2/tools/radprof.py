"""Radial profile (median gray over angles) around a centre given in mm; prints r_mm: gray."""
import sys, numpy as np
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float).mean(2)
cx, cy, rmax = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); step = float(sys.argv[5]) if len(sys.argv) > 5 else 0.25
a0, a1 = (float(sys.argv[6]), float(sys.argv[7])) if len(sys.argv) > 7 else (0, 360)
px, py = X0 + cx * S, Y0 + cy * S
out = []
for r in np.arange(0, rmax, step):
    ang = np.radians(np.arange(a0, a1, 2))
    xs = (px + r * S * np.cos(ang)).astype(int); ys = (py + r * S * np.sin(ang)).astype(int)
    v = im[ys, xs]
    out.append(f'{r:.2f}:{int(np.median(v))}')
print(' '.join(out))
