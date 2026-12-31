import sys, numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]))
a = im[..., 3]
H, W = a.shape
cols = (a > 128).sum(0); rows = (a > 128).sum(1)
print('size', W, H)
xs = np.where(cols > 0)[0]; ys = np.where(rows > 0)[0]
print('any-opaque bbox x', xs[0], xs[-1], 'y', ys[0], ys[-1])
# rows/cols where most of the span is opaque
xs2 = np.where(cols > 0.5 * cols.max())[0]; ys2 = np.where(rows > 0.5 * rows.max())[0]
print('half bbox x', xs2[0], xs2[-1], 'y', ys2[0], ys2[-1])
# profile of edge: for each row in middle band, leftmost and rightmost opaque
for y in range(ys[0], ys[-1], 100):
    r = np.where(a[y] > 128)[0]
    if len(r): print('row', y, r[0], r[-1], r[-1]-r[0])
for x in range(xs[0], xs[-1], 250):
    c = np.where(a[:, x] > 128)[0]
    if len(c): print('col', x, c[0], c[-1], c[-1]-c[0])
