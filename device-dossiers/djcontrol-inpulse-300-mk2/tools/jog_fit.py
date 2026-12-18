"""Fit circles to the jog rings on a top render: the white top ring (peak brightness) and the outer edge of the dark
well (dark -> panel step). usage: python3 -I tools/jog_fit.py <image> cx cy r_ring0 r_ring1 r_well0 r_well1 [label_r0 label_r1]"""
import sys, math, json, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
cx, cy = float(sys.argv[2]), float(sys.argv[3]); a0, a1, w0, w1 = map(float, sys.argv[4:8])
lab = list(map(float, sys.argv[8:10])) if len(sys.argv) > 9 else None
def samp(x, y):
    xi, yi = int(x), int(y); fx, fy = x - xi, y - yi
    p = im[yi:yi + 2, xi:xi + 2]
    return p[0, 0] * (1 - fx) * (1 - fy) + p[0, 1] * fx * (1 - fy) + p[1, 0] * (1 - fx) * fy + p[1, 1] * fx * fy
def fit(pts):
    P = np.array(pts); A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1)
    s = np.linalg.lstsq(A, b, rcond=None)[0]; r = math.sqrt(s[2] + s[0] ** 2 + s[1] ** 2)
    res = np.sqrt(((P - s[:2]) ** 2).sum(1)) - r
    return s[0], s[1], r, float(np.abs(res).mean())
def rays(r0, r1, mode):
    pts = []
    for k in range(360):
        t = math.radians(k); rs = np.arange(r0, r1, 0.25)
        v = np.array([samp(cx + r * math.cos(t), cy + r * math.sin(t)) for r in rs])
        if mode == 'peak':
            i = int(v.argmax());
            if v[i] < 150: continue
            # centroid of the bright run
            m = v > (v[i] * 0.6); idx = np.where(m)[0]; rr = (rs[idx] * v[idx]).sum() / v[idx].sum()
        else:  # last dark->bright step going outward (panel edge)
            g = np.diff(v); i = int(g.argmax()); rr = rs[i] + 0.125
            if g[i] < 12: continue
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    return pts
out = {}
for name, (r0, r1, mode) in {'top_ring': (a0, a1, 'peak'), 'well_edge': (w0, w1, 'step')}.items():
    p = rays(r0, r1, mode); x, y, r, e = fit(p)
    # one refit dropping outliers
    P = np.array(p); d = np.abs(np.sqrt(((P - [x, y]) ** 2).sum(1)) - r); p2 = [tuple(q) for q, dd in zip(P, d) if dd < 2.5]
    x, y, r, e = fit(p2)
    out[name] = {'cx': round(x, 2), 'cy': round(y, 2), 'r': round(r, 2), 'dia': round(2 * r, 2), 'mean_res_px': round(e, 2), 'n': len(p2)}
if lab:
    p = rays(lab[0], lab[1], 'peak'); x, y, r, e = fit(p); out['label_ring'] = {'cx': round(x, 2), 'cy': round(y, 2), 'dia': round(2 * r, 2), 'mean_res_px': round(e, 2), 'n': len(p)}
print(json.dumps(out))
