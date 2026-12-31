"""Print the alpha silhouette extents of a maker render (rows and columns), to read heights and widths.
usage: python3 -I silhouette.py <image> [row|col] [step]"""
import sys, numpy as np
from PIL import Image
im = Image.open(sys.argv[1]); a = np.array(im.convert('RGBA'))[:, :, 3] > 128
mode = sys.argv[2] if len(sys.argv) > 2 else 'row'; step = int(sys.argv[3]) if len(sys.argv) > 3 else 20
ys, xs = np.where(a); print('size', im.size, 'bbox x', xs.min(), xs.max(), 'y', ys.min(), ys.max())
if mode == 'row':
    for y in range(ys.min(), ys.max() + 1, step):
        r = np.where(a[y])[0]
        # runs
        runs = []; s = r[0]; p = r[0]
        for v in r[1:]:
            if v != p + 1: runs.append((s, p)); s = v
            p = v
        runs.append((s, p)); print(y, runs[:6])
else:
    for x in range(xs.min(), xs.max() + 1, step):
        c = np.where(a[:, x])[0]
        runs = []; s = c[0]; p = c[0]
        for v in c[1:]:
            if v != p + 1: runs.append((s, p)); s = v
            p = v
        runs.append((s, p)); print(x, runs[:6])
