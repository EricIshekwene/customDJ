"""Fit circles to the jog wheel rings on the Serato top render: the outer edge of the silver skirt (panel level),
the inner edge of the silver skirt, the thin white ring on the platter top and the centre label ring."""
import cv2, numpy as np, math, json, sys
img = cv2.imread('raw/diagrams/serato_top-down-flat-xl.jpg'); L = cv2.GaussianBlur(img.max(2).astype(np.float32), (3, 3), 0.7)
K, OX, OY = 1599.5 / 542.0, 101.5, 174.5
def fit(pts):
    p = np.array(pts); A = np.c_[2 * p[:, 0], 2 * p[:, 1], np.ones(len(p))]; b = (p ** 2).sum(1)
    cx, cy, c = np.linalg.lstsq(A, b, rcond=None)[0]; r = math.sqrt(c + cx * cx + cy * cy)
    res = np.sqrt(((p - [cx, cy]) ** 2).sum(1)) - r; return cx, cy, r, float(np.abs(res).mean())
def ray(cx, cy, a, r0, r1):
    rs = np.arange(r0, r1, 0.5); xs = cx + rs * math.cos(a); ys = cy + rs * math.sin(a)
    v = cv2.remap(L, xs.astype(np.float32).reshape(1, -1), ys.astype(np.float32).reshape(1, -1), cv2.INTER_LINEAR).ravel(); return rs, v
out = {}
for name, (cx, cy) in {'left': (372.0, 482.0), 'right': (1431.0, 481.0)}.items():
    outer, inner, white, label = [], [], [], []
    for a in np.radians(np.arange(0, 360, 4)):
        rs, v = ray(cx, cy, a, 150, 260); d = np.diff(v)
        # outer silver edge: the last big drop going outward between r 215 and 250
        i = np.where((rs[:-1] > 215) & (rs[:-1] < 250))[0]; j = i[np.argmin(d[i])]; outer.append((cx + rs[j] * math.cos(a), cy + rs[j] * math.sin(a)))
        # inner silver edge: the big rise between r 190 and 225
        i = np.where((rs[:-1] > 188) & (rs[:-1] < 224))[0]; j = i[np.argmax(d[i])]; inner.append((cx + rs[j] * math.cos(a), cy + rs[j] * math.sin(a)))
        # white ring on the top: the brightest sample between r 160 and 185
        i = np.where((rs > 160) & (rs < 185))[0]; j = i[np.argmax(v[i])]; white.append((cx + rs[j] * math.cos(a), cy + rs[j] * math.sin(a)))
        rs2, v2 = ray(cx, cy, a, 60, 90); j = np.argmax(v2); label.append((cx + rs2[j] * math.cos(a), cy + rs2[j] * math.sin(a)))
    R = {}
    for k, pts in (('silver_outer', outer), ('silver_inner', inner), ('top_white_ring', white), ('label_ring', label)):
        fx, fy, fr, e = fit(pts); R[k] = {'x_mm': round((fx - OX) / K, 2), 'y_mm': round((fy - OY) / K, 2), 'dia_mm': round(2 * fr / K, 2), 'fit_px': round(e, 2)}
    out[name] = R
print(json.dumps(out, indent=1)); json.dump(out, open('work/jog_fit.json', 'w'), indent=1)
