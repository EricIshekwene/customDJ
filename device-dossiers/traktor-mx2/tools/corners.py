"""corners.py img [thresh] [x0 y0 x1 y1]: four corners of the dark body on a light background (extremes of x+y, x-y),
refined by fitting lines to the body edges. Prints rear_left rear_right front_right front_left as x,y."""
import sys, numpy as np
from PIL import Image
im = Image.open(sys.argv[1])
if im.mode in ('RGBA', 'LA', 'P'):
    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg
g = np.asarray(im.convert('L')).astype(float); th = float(sys.argv[2]) if len(sys.argv) > 2 else 110
m = g < th
if len(sys.argv) > 6:
    x0, y0, x1, y1 = map(int, sys.argv[3:7]); mm = np.zeros_like(m); mm[y0:y1, x0:x1] = m[y0:y1, x0:x1]; m = mm
# keep the biggest band: rows/cols with many dark pixels
rows = m.sum(1); cols = m.sum(0)
H, W = m.shape
def edge_pts(axis, side):
    pts = []
    rng = range(H) if axis == 'row' else range(W)
    for i in rng:
        line = m[i] if axis == 'row' else m[:, i]
        if line.sum() < 0.5 * (cols.max() if axis == 'col' else rows.max()): continue
        idx = np.where(line)[0]; pts.append((i, idx[0] if side == 0 else idx[-1]))
    return np.array(pts, float)
L = edge_pts('row', 0); R = edge_pts('row', 1); T = edge_pts('col', 0); B = edge_pts('col', 1)
def fit(P, swap):  # x = a*y + b for left/right (swap False: pts are (y, x)); y = a*x + b for top/bottom
    a, b = np.polyfit(P[:, 0], P[:, 1], 1); return a, b
def trim(P):  # drop the ends (rounded corners, protrusions)
    n = len(P); return P[int(n * 0.1):int(n * 0.9)]
lx = fit(trim(L), 0); rx = fit(trim(R), 0); ty = fit(trim(T), 0); by = fit(trim(B), 0)
def X(lin, ln):  # intersect x = a1*y + b1 with y = a2*x + b2
    a1, b1 = lin; a2, b2 = ln; y = (a2 * b1 + b2) / (1 - a2 * a1); return a1 * y + b1, y
c = [X(lx, ty), X(rx, ty), X(rx, by), X(lx, by)]
print(' '.join(f'{x:.1f},{y:.1f}' for x, y in c))
print('size', W, H, 'width top', round(c[1][0] - c[0][0], 1), 'width bottom', round(c[2][0] - c[3][0], 1), 'h left', round(c[3][1] - c[0][1], 1), 'h right', round(c[2][1] - c[1][1], 1))
