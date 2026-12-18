"""Radial brightness profiles around a centre in an image; prints mean profile and per-angle edge radii.
usage: python3 -I radial.py <image> cx cy r0 r1 [n_angles] [a0 a1 deg]"""
import sys, math, numpy as np
from PIL import Image
a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('L')).astype(float)
cx, cy, r0, r1 = map(float, a[1:5]); n = int(a[5]) if len(a) > 5 else 72
A0, A1 = (float(a[6]), float(a[7])) if len(a) > 7 else (0, 360)
rs = np.arange(r0, r1, 0.5); prof = []
for k in range(n):
    t = math.radians(A0 + (A1 - A0) * k / n)
    xs = cx + rs * math.cos(t); ys = cy + rs * math.sin(t)
    ok = (xs >= 0) & (xs < im.shape[1] - 1) & (ys >= 0) & (ys < im.shape[0] - 1)
    v = np.full(len(rs), np.nan); v[ok] = im[ys[ok].astype(int), xs[ok].astype(int)]; prof.append(v)
prof = np.array(prof); m = np.nanmedian(prof, 0)
for r, v in zip(rs[::2], m[::2]): print(f'{r:7.1f} {v:6.1f} ' + '#' * int(v / 6))
