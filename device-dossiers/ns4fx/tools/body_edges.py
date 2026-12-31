"""Find the dark body's edges in a straight-on top render on a white background.

usage: python3 -I body_edges.py <image> [thresh]
Prints, for sample rows and columns, the first and last pixel darker than thresh (default 120), so the body width
and depth can be read where nothing protrudes (sub-pixel by linear interpolation across the edge)."""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float); T = float(sys.argv[2]) if len(sys.argv) > 2 else 120
H, W = im.shape
def edges(v):
    idx = np.where(v < T)[0]
    if len(idx) == 0: return None
    a, b = idx[0], idx[-1]
    fa = a - 1 + (v[a - 1] - T) / (v[a - 1] - v[a]) if a > 0 else a
    fb = b + (v[b] - T) / (v[b] - v[b + 1]) * -1 + 1 if b < len(v) - 1 else b
    fb = b + (T - v[b]) / (v[b + 1] - v[b]) if b < len(v) - 1 else b
    return round(fa + 0.5, 2), round(fb + 0.5, 2)
print('size', W, H)
for y in np.linspace(H * 0.25, H * 0.75, 11).astype(int): print('row', y, edges(im[y]))
for x in np.linspace(W * 0.1, W * 0.9, 17).astype(int): print('col', x, edges(im[:, x]))
