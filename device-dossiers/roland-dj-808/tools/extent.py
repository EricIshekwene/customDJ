"""Body extents on a white-background render: python3 -I extent.py <img> [thr]. Prints, per row band and column band,
the first and last non-white pixel so the body edges (and anything sticking out) can be read."""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(int); thr = int(sys.argv[2]) if len(sys.argv) > 2 else 200
H, W = im.shape; m = im < thr
rows = np.where(m.any(1))[0]; cols = np.where(m.any(0))[0]
print('size', W, H, 'non-white rows', rows.min(), rows.max(), 'cols', cols.min(), cols.max())
for y in range(0, H, max(1, H // 40)):
    xs = np.where(m[y])[0]
    if len(xs): print('row', y, 'x', xs.min(), xs.max())
for x in range(0, W, max(1, W // 40)):
    ys = np.where(m[:, x])[0]
    if len(ys): print('col', x, 'y', ys.min(), ys.max())
