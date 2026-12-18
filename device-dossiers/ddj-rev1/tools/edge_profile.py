"""Silhouette height profile (mm above desk) of the maker rear (4) and front (5) edge renders, scaled by the 526 mm width.
usage: python3 -I edge_profile.py x0 x1 step   (x in unit mm from the left, as seen from the front)"""
import sys, numpy as np
from PIL import Image
x0, x1, st = map(float, sys.argv[1:4])
for i, name in ((4, 'rear'), (5, 'front')):
    a = np.asarray(Image.open(f'raw/photos-official/pioneerdj_ddj-rev1_{i}.png')); al = a[:, :, 3] > 128
    ys, xs = np.where(al); L, R = xs.min(), xs.max(); k = (R - L + 1) / 526.0; yb = ys.max() + 0.5
    out = []
    for xm in np.arange(x0, x1 + 1e-6, st):
        px = L + xm * k if i == 5 else R + 1 - xm * k   # rear view is mirrored
        col = np.where(al[:, int(px)])[0]; out.append(f'{xm:.1f}:{(yb - col.min()) / k:.1f}')
    print(name, ' '.join(out))
