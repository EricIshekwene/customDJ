"""Fit the four top-plate edges of a straight top render as lines (sub-pixel threshold crossing on many rows/columns)
and print the corners rear-left, rear-right, front-right, front-left plus px/mm for a given width.
usage: python3 -I tools/plate_corners.py <image> <threshold> <light_bg 1|0> <width_mm> [margin_px]"""
import sys, json
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float); thr = float(sys.argv[2]); light = sys.argv[3] == '1'; Wmm = float(sys.argv[4])
mg = int(sys.argv[5]) if len(sys.argv) > 5 else 40
m = (a < thr) if light else (a > thr)
H, W = a.shape
ys = np.where(m.any(1))[0]; xs = np.where(m.any(0))[0]; Y0, Y1, X0, X1 = ys.min(), ys.max(), xs.min(), xs.max()
def cross(prof, i0, step):  # sub-pixel crossing of thr walking from i0 in direction step
    i = i0
    while 0 <= i + step < len(prof) and not ((prof[i] < thr) if light else (prof[i] > thr)): i += step
    p0, p1 = prof[i - step], prof[i]
    t = (p0 - thr) / (p0 - p1) if p0 != p1 else 0
    return i - step + t * step
L, R, T, B = [], [], [], []
for y in range(Y0 + mg, Y1 - mg, 4):
    L.append((cross(a[y], max(0, X0 - 5), 1), y)); R.append((cross(a[y], min(W - 1, X1 + 5), -1), y))
for x in range(X0 + mg, X1 - mg, 4):
    T.append((x, cross(a[:, x], max(0, Y0 - 5), 1))); B.append((x, cross(a[:, x], min(H - 1, Y1 + 5), -1)))
def fitv(P):  # x = a*y + b, robust
    P = np.array(P); 
    for _ in range(3):
        c = np.polyfit(P[:, 1], P[:, 0], 1); r = P[:, 0] - np.polyval(c, P[:, 1]); s = np.median(np.abs(r)) * 3 + 0.3; P = P[np.abs(r) < s]
    return c, float(np.abs(r).mean())
def fith(P):
    P = np.array(P)
    for _ in range(3):
        c = np.polyfit(P[:, 0], P[:, 1], 1); r = P[:, 1] - np.polyval(c, P[:, 0]); s = np.median(np.abs(r)) * 3 + 0.3; P = P[np.abs(r) < s]
    return c, float(np.abs(r).mean())
(cl, el), (cr, er), (ct, et), (cb, eb) = fitv(L), fitv(R), fith(T), fith(B)
def meet(cv, ch):  # x = a y + b ; y = c x + d
    a_, b_ = cv; c_, d_ = ch; y = (c_ * b_ + d_) / (1 - c_ * a_); return [round(a_ * y + b_, 2), round(y, 2)]
C = [meet(cl, ct), meet(cr, ct), meet(cr, cb), meet(cl, cb)]
wt = np.hypot(C[1][0] - C[0][0], C[1][1] - C[0][1]); wb = np.hypot(C[2][0] - C[3][0], C[2][1] - C[3][1])
hl = np.hypot(C[3][0] - C[0][0], C[3][1] - C[0][1]); hr = np.hypot(C[2][0] - C[1][0], C[2][1] - C[1][1])
k = (wt + wb) / 2 / Wmm
print(json.dumps({'corners_rl_rr_fr_fl': C, 'width_top_px': round(wt, 2), 'width_bottom_px': round(wb, 2), 'height_left_px': round(hl, 2), 'height_right_px': round(hr, 2),
                  'px_per_mm': round(k, 4), 'depth_mm': round((hl + hr) / 2 / k, 2), 'rot_deg': round(float(np.degrees(np.arctan(ct[0]))), 3), 'fit_err_px': [round(e, 2) for e in (el, er, et, eb)]}))
