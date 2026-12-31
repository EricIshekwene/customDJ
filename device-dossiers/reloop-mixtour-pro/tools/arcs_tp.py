"""Fit circles to printed white arcs (filter and dry/wet scales) and round key rims on the maker top render.
usage: python3 -I arcs_tp.py <image>"""
import sys, math
import numpy as np, cv2
X0, Y0, K = 557.97, 103.09, 670.67 / 129.0
rgb = cv2.imread(sys.argv[1])[:, :, ::-1].astype(int); L = rgb.mean(2)
ys, xs = np.mgrid[0:rgb.shape[0], 0:rgb.shape[1]]
def fit(cx, cy, r0, r1, thr=200, ymax=None, ymin=None):
    px, py = X0 + cx * K, Y0 + cy * K; d = np.hypot(xs - px, ys - py) / K
    m = (d > r0) & (d < r1) & (L > thr) & (np.abs(rgb[:, :, 0] - rgb[:, :, 2]) < 40)
    if ymax is not None: m &= ys < Y0 + ymax * K
    if ymin is not None: m &= ys > Y0 + ymin * K
    q = np.c_[(xs[m] - X0) / K, (ys[m] - Y0) / K]
    for it in range(3):
        A = np.c_[2 * q[:, 0], 2 * q[:, 1], np.ones(len(q))]; b = (q ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
        r = math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2); res = np.abs(np.hypot(q[:, 0] - s[0], q[:, 1] - s[1]) - r); q = q[res < max(0.25, np.percentile(res, 80))]
    return round(s[0], 2), round(s[1], 2), round(r, 2), len(q)
print('filter_l arc', fit(20.6, 127.9, 10.5, 13.2, ymin=119))
print('filter_r arc', fit(108.5, 127.9, 10.5, 13.2, ymin=119))
print('drywet arc', fit(64.6, 163.7, 10.6, 13.0, thr=170))
print('mode_l rim', fit(42.5, 62.0, 2.3, 3.8, thr=150))
print('mode_r rim', fit(86.8, 62.0, 2.3, 3.8, thr=150))
print('shift rim', fit(64.5, 200.8, 2.3, 4.2, thr=150))
