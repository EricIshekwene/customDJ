"""Sub-pixel body edges of a top image on a dark or light background.
usage: python3 -I edges.py <image> <thr> [bg=dark|light]  -> left/right x per row band and top/bottom y per column band"""
import sys, numpy as np
from PIL import Image
f, thr = sys.argv[1], float(sys.argv[2]); bg = sys.argv[3] if len(sys.argv) > 3 else 'dark'
g = np.asarray(Image.open(f).convert('RGB')).astype(float).mean(axis=2)
if bg == 'light': g = 255 - g
H, W = g.shape
def cross(v, t):  # first index where v crosses t, linear interpolation
    i = np.where(v > t)[0]
    if len(i) == 0: return None
    i = i[0]; return i - 1 + (t - v[i - 1]) / (v[i] - v[i - 1]) if i > 0 else 0.0
L, R, T, B = [], [], [], []
for y in range(int(H * 0.3), int(H * 0.7), 10):
    L.append(cross(g[y], thr)); r = cross(g[y][::-1], thr); R.append(W - 1 - r)
for x in range(int(W * 0.25), int(W * 0.75), 10):
    T.append(cross(g[:, x], thr)); b = cross(g[:, x][::-1], thr); B.append(H - 1 - b)
for n, a in (('left', L), ('right', R), ('top', T), ('bottom', B)):
    a = np.array([v for v in a if v is not None]); print(f'{n:6s} median {np.median(a):8.2f}  min {a.min():8.2f} max {a.max():8.2f}')
