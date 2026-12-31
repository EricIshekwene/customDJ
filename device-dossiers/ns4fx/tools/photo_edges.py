"""Fit the four body edge lines of a dark unit on a light background in a photo and intersect them (top-face corners).

usage: python3 -I photo_edges.py <image> <thresh> <left: y0,y1> <right: y0,y1> <rear: x0,x1> <front: x0,x1>
Each edge is sampled along the given range (first pixel darker than thresh, scanning inward from the border) and fitted
with a robust line (cv2.fitLine, Huber). Prints the corners rear-left, rear-right, front-right, front-left in px."""
import sys, json
import numpy as np, cv2
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float); T = float(sys.argv[2])
rng = [tuple(map(int, s.split(','))) for s in sys.argv[3:7]]
H, W = im.shape
def first(v):
    i = np.where(v < T)[0]
    return None if len(i) == 0 else i[0]
pts = {'left': [], 'right': [], 'rear': [], 'front': []}
for y in range(*rng[0], 4):
    i = first(im[y]); pts['left'].append((i, y)) if i is not None else None
for y in range(*rng[1], 4):
    i = first(im[y][::-1]); pts['right'].append((W - 1 - i, y)) if i is not None else None
for x in range(*rng[2], 4):
    i = first(im[:, x]); pts['rear'].append((x, i)) if i is not None else None
for x in range(*rng[3], 4):
    i = first(im[:, x][::-1]); pts['front'].append((x, H - 1 - i)) if i is not None else None
L = {}
for k, p in pts.items():
    a = np.array(p, np.float32); vx, vy, x0, y0 = cv2.fitLine(a, cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
    n = np.array([-vy, vx]); c = n @ np.array([x0, y0]); res = a @ n - c
    L[k] = (n, c); print(k, 'n', len(a), 'resid px median', round(float(np.median(np.abs(res))), 2), 'max', round(float(np.abs(res).max()), 1))
def X(a, b):
    A = np.array([L[a][0], L[b][0]]); bb = np.array([L[a][1], L[b][1]]); return [round(float(v), 1) for v in np.linalg.solve(A, bb)]
C = {'rear_left': X('rear', 'left'), 'rear_right': X('rear', 'right'), 'front_right': X('front', 'right'), 'front_left': X('front', 'left')}
print(json.dumps(C))
