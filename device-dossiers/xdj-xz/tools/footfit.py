"""Fit a foot centre (panel x, y) from silhouette extremes in a solved camera image.
usage: footfit.py <cam.json> <r_mm> <z_lo> <z_hi> <xmin_px> <xmax_px|nan> <ymax_px> <x0> <y0>"""
import sys, json, math, numpy as np, cv2
c = json.load(open(sys.argv[1])); W, D = c['W'], c['D']
K = np.array([[c['f'], 0, c['cx']], [0, c['f'], c['cy']], [0, 0, 1.0]]); rv, tv = np.array(c['rvec']), np.array(c['tvec'])
r, zl, zh = map(float, sys.argv[2:5]); xmin, xmax, ymax = map(float, sys.argv[5:8]); x0, y0 = map(float, sys.argv[8:10])
a = np.linspace(0, 2 * math.pi, 180, endpoint=False)
def ext(xc, yc):
    P = np.concatenate([np.stack([xc + r * np.cos(a) - W / 2, np.full_like(a, z), yc + r * np.sin(a) - D / 2], 1) for z in (zl, zh)])
    p, _ = cv2.projectPoints(P, rv, tv, K, None); p = p.reshape(-1, 2); return p[:, 0].min(), p[:, 0].max(), p[:, 1].max()
best = None
for xc in np.arange(x0 - 30, x0 + 30.01, 0.5):
    for yc in np.arange(y0 - 60, y0 + 60.01, 0.5):
        e = ext(xc, yc); err = (e[0] - xmin) ** 2 + (e[2] - ymax) ** 2 + (0 if math.isnan(xmax) else (e[1] - xmax) ** 2)
        if best is None or err < best[0]: best = (err, xc, yc, e)
print('centre x %.1f y %.1f  rms %.1f px  pred extremes %s' % (best[1], best[2], math.sqrt(best[0] / 3), [round(v) for v in best[3]]))
