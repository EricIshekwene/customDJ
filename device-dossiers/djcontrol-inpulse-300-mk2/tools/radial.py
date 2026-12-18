"""Radial grey profiles round a centre (for jog rings). usage: python3 -I tools/radial.py <image> cx cy rmax [angles...]"""
import sys, numpy as np, math
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
cx, cy, rmax = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
angs = [float(a) for a in sys.argv[5:]] or [0, 90, 180, 270]
for a in angs:
    t = math.radians(a); vals = []
    for r in range(0, rmax):
        x, y = cx + r * math.cos(t), cy + r * math.sin(t)
        vals.append(int(im[int(round(y)), int(round(x))]))
    print(f'angle {a:5.0f}:', ' '.join(f'{r}:{v}' for r, v in enumerate(vals) if r % 2 == 0 and r > 40))
