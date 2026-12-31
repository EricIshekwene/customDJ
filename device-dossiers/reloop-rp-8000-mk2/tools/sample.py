"""Sample median colours at deck mm points on a top image with body bounds x0 x1 y0 y1 (px): python3 -I sample.py img x0 x1 y0 y1 W D 'x,y,r;x,y,r;...'"""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
x0, x1, y0, y1, W, D = map(float, sys.argv[2:8])
kx, ky = (x1 - x0) / W, (y1 - y0) / D
for s in sys.argv[8].split(';'):
    x, y, r = map(float, s.split(','))
    px, py, rr = x0 + x * kx, y0 + y * ky, max(1, r * kx)
    sub = a[int(py - rr):int(py + rr) + 1, int(px - rr):int(px + rr) + 1].reshape(-1, 3)
    m = np.median(sub, 0); mx = sub[sub.sum(1).argmax()]
    print(f'{x:6.1f},{y:6.1f}: median #{int(m[0]):02x}{int(m[1]):02x}{int(m[2]):02x}  brightest #{int(mx[0]):02x}{int(mx[1]):02x}{int(mx[2]):02x}')
