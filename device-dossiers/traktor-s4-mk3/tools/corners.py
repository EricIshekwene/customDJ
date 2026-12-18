"""Find the four top-face corners of a dark body on a light background: per-row and per-column threshold
crossings, robust line fit for each edge, intersections.
usage: python3 -I corners.py <img> [thr=128] [margin_frac=0.06]  -> prints corners RL RR FR FL (px)"""
import sys, json
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]); thr = float(sys.argv[2]) if len(sys.argv) > 2 else 128; mf = float(sys.argv[3]) if len(sys.argv) > 3 else 0.06
if im.mode == 'RGBA':
    a = np.array(im).astype(float); g = a[..., :3].mean(2) * a[..., 3] / 255 + 255 * (1 - a[..., 3] / 255)
else: g = np.array(im.convert('L')).astype(float)
H, W = g.shape; dark = g < thr
ys, xs = np.nonzero(dark); x0, x1, y0, y1 = np.percentile(xs, 0.5), np.percentile(xs, 99.5), np.percentile(ys, 0.5), np.percentile(ys, 99.5)
def cross(v, start, step):
    i = start
    while 0 <= i + step < len(v):
        if v[i] >= thr and v[i + step] < thr: return i + step * (v[i] - thr) / (v[i] - v[i + step])
        i += step
    return None
def fit(pts):  # fit u = a*v + b robustly (iterative trimming)
    p = np.array([q for q in pts if q[0] is not None], float); keep = np.ones(len(p), bool)
    for _ in range(5):
        A = np.vstack([p[keep, 1], np.ones(keep.sum())]).T; a, b = np.linalg.lstsq(A, p[keep, 0], rcond=None)[0]
        r = np.abs(p[:, 0] - (a * p[:, 1] + b)); keep = r < max(1.0, np.median(r[keep]) * 3)
    return a, b, float(np.sqrt(np.mean(r[keep] ** 2))), int(keep.sum())
rows = np.linspace(y0 + (y1 - y0) * mf, y1 - (y1 - y0) * mf, 60).astype(int); cols = np.linspace(x0 + (x1 - x0) * mf, x1 - (x1 - x0) * mf, 90).astype(int)
L = fit([(cross(g[y], max(0, int(x0) - 40), 1), y) for y in rows]); R = fit([(cross(g[y], min(W - 1, int(x1) + 40), -1), y) for y in rows])
T = fit([(cross(g[:, x], max(0, int(y0) - 40), 1), x) for x in cols]); B = fit([(cross(g[:, x], min(H - 1, int(y1) + 40), -1), x) for x in cols])
def meet(V, Hh):  # V: x = a*y + b ; Hh: y = c*x + d
    a, b = V[:2]; c, d = Hh[:2]; y = (c * b + d) / (1 - a * c); return [round(a * y + b, 2), round(y, 2)]
C = {'rear_left': meet(L, T), 'rear_right': meet(R, T), 'front_right': meet(R, B), 'front_left': meet(L, B)}
print(json.dumps({'corners': C, 'edge_rms_px': {'left': round(L[2], 2), 'right': round(R[2], 2), 'top': round(T[2], 2), 'bottom': round(B[2], 2)}}))
