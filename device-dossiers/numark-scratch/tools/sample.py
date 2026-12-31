"""Median colour of small patches. usage: python3 -I tools/sample.py img name:x,y,r ..."""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
for s in sys.argv[2:]:
    n, xy = s.split(':'); x, y, r = map(int, xy.split(','))
    p = a[y - r:y + r + 1, x - r:x + r + 1].reshape(-1, 3); m = np.median(p, 0).astype(int)
    print(f'{n:14s} #{m[0]:02x}{m[1]:02x}{m[2]:02x}  {m.tolist()}')
