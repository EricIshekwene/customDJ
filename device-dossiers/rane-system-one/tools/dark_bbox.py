"""Bounding box and row/column extents of the dark body on a white-background render.
usage: python3 -I dark_bbox.py <img> [thresh=120] [rows y1,y2,...] [cols x1,x2,...]"""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
im = np.asarray(Image.open(sys.argv[1]).convert('L')); t = int(sys.argv[2]) if len(sys.argv) > 2 else 120
m = im < t
ys, xs = np.where(m)
print('size', im.shape[::-1], 'dark bbox x', xs.min(), xs.max(), 'y', ys.min(), ys.max())
if len(sys.argv) > 3 and sys.argv[3] != '-':
    for y in map(int, sys.argv[3].split(',')):
        r = np.where(m[y])[0]; print('row', y, 'x', r.min() if len(r) else None, r.max() if len(r) else None)
if len(sys.argv) > 4:
    for x in map(int, sys.argv[4].split(',')):
        c = np.where(m[:, x])[0]; print('col', x, 'y', c.min() if len(c) else None, c.max() if len(c) else None)
