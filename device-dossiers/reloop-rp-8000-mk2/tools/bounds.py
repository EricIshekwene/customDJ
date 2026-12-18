"""Find the dark body bounds in a white-background top image: python3 -I bounds.py img [thresh]"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float); t = float(sys.argv[2]) if len(sys.argv) > 2 else 120
m = a < t
cols = np.where(m.mean(0) > 0.5)[0]; rows = np.where(m.mean(1) > 0.5)[0]
print('cols', cols.min(), cols.max(), 'rows', rows.min(), rows.max())
# subpixel: profile across the middle
H, W = a.shape
r = (rows.min() + rows.max()) // 2; c = (cols.min() + cols.max()) // 2
def edge(prof, rising):
    p = prof; thr = (p.max() + p.min()) / 2
    idx = np.where(p < thr)[0]
    return idx.min(), idx.max()
for rr in (r - 200, r, r + 200):
    print('row', rr, edge(a[rr, :], 0))
for cc in (c - 300, c, c + 300):
    print('col', cc, edge(a[:, cc], 0))
