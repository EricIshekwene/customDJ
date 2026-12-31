"""Sub-pixel body edges of the maker top render (white background, dark body).
usage: python3 -I edges_tp.py <image>"""
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
def cross(profile, start, step):
    # first index (sub-pixel) where profile falls below the half level between background and body
    bg, body = 250.0, 40.0; half = (bg + body) / 2
    i = start
    while 0 < i < len(profile) - 1 and profile[i] > half: i += step
    j = i - step; v0, v1 = profile[j], profile[i]
    return j + step * (v0 - half) / (v0 - v1)
L, Rr, T, B = [], [], [], []
for y in range(300, 1500, 20):
    L.append(cross(a[y], 450, 1)); Rr.append(cross(a[y], 1350, -1))
for x in list(range(600, 860, 20)) + list(range(940, 1190, 20)):
    T.append(cross(a[:, x], 30, 1)); B.append(cross(a[:, x], 1790, -1))
f = lambda v: (round(float(np.median(v)), 2), round(float(np.std(v)), 2))
print('left', f(L), 'right', f(Rr), 'top', f(T), 'bottom', f(B))
l, r, t, b = np.median(L), np.median(Rr), np.median(T), np.median(B)
print('width px', round(r - l, 2), 'depth px', round(b - t, 2), 'ratio', round((b - t) / (r - l), 4))
