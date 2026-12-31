"""Radial brightness profile of a top image about a centre: python3 -I radial.py <img> cx cy r0 r1 [a0 a1 deg]"""
import sys, numpy as np
from PIL import Image
f = sys.argv[1]; cx, cy, r0, r1 = map(float, sys.argv[2:6]); a0, a1 = (float(sys.argv[6]), float(sys.argv[7])) if len(sys.argv) > 7 else (0, 360)
g = np.asarray(Image.open(f).convert('RGB')).astype(float).mean(axis=2)
ang = np.radians(np.arange(a0, a1, 0.5)); out = []
for r in np.arange(r0, r1, 0.5):
    xs = (cx + r * np.cos(ang)).astype(int); ys = (cy + r * np.sin(ang)).astype(int)
    out.append((r, np.median(g[ys, xs])))
for r, v in out: print(f'{r:7.1f} {v:6.1f} ' + '#' * int(v / 4))
