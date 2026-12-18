"""Silhouette profile of a straight-on maker elevation (black background): per column the top-most and bottom-most
non-background pixel, and per row the left/right extents. usage: python3 -I tools/measure/elev.py img thr [rows...]"""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(int); thr = int(sys.argv[2])
m = im > thr; H, W = m.shape
cols = np.where(m.any(0))[0]; rows = np.where(m.any(1))[0]
print('image', W, H, 'object cols', cols.min(), cols.max(), 'rows', rows.min(), rows.max())
for r in map(int, sys.argv[3:]):
    xs = np.where(m[r])[0]; print('row', r, 'x', xs.min() if len(xs) else None, xs.max() if len(xs) else None)
# column profile every 50 px
top = [(c, int(np.argmax(m[:, c])), int(H - 1 - np.argmax(m[::-1, c]))) for c in range(0, W, 50) if m[:, c].any()]
print('col top/bottom:', ' '.join(f'{c}:{t}-{b}' for c, t, b in top))
