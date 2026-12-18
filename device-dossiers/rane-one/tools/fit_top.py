"""Fit a near-orthographic top image (scale + offset only) to the dossier's top layout and report the residuals.

usage: python3 -I tools/fit_top.py <dossier.json> <image> <k_px_per_mm> <ox,oy> <out.json> [ids...]
  k, ox, oy: a first guess (image px of the rear-left top corner); each control is then found in the image as the
  bright blob (lit key / pad / white knob cap) nearest its predicted centre, and x_px = ox + k*x, y_px = oy + k*y
  (one scale, and also separate kx, ky) is fitted by least squares. Prints the residuals in px and mm.
Reads the image only through Pillow / OpenCV; nothing from raw/ is run."""
import sys, json
import numpy as np, cv2

dz, img_path, k0, o0, out = sys.argv[1:6]
ids = sys.argv[6:]
d = json.load(open(dz)); k0 = float(k0); ox0, oy0 = map(float, o0.split(','))
im = cv2.imread(img_path); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); V = hsv[..., 2].astype(float)
C = {c['id']: c for c in d['top_panel']['controls']}
if not ids:
    ids = [c['id'] for c in d['top_panel']['controls'] if c['type'] in ('performance_pad', 'button') and c.get('w', 0) <= 22 and c['surface'] == 'top']
rows = []
for cid in ids:
    c = C[cid]; px, py = ox0 + k0 * c['x'], oy0 + k0 * c['y']
    half = (max(c.get('w', 0), c.get('d', 0), c.get('dia', 0)) / 2 + 2.5) * k0
    x0, x1, y0, y1 = int(px - half), int(px + half), int(py - half), int(py + half)
    win = V[y0:y1, x0:x1]
    if win.size == 0: continue
    thr = max(110.0, np.percentile(win, 70))
    mask = (win >= thr).astype(np.uint8)
    n, lab, stats, cents = cv2.connectedComponentsWithStats(mask, 8)
    if n < 2: continue
    # the component whose centroid is nearest the window centre, of reasonable size
    best = None
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] < 0.15 * (half * 2) ** 2 * 0.25: continue
        cx, cy = cents[i]; dd = (cx - half) ** 2 + (cy - half) ** 2
        if best is None or dd < best[0]: best = (dd, cx + x0, cy + y0, stats[i, cv2.CC_STAT_AREA])
    if best is None: continue
    rows.append((cid, c['x'], c['y'], best[1], best[2]))
A = np.array([[r[1], r[2]] for r in rows]); B = np.array([[r[3], r[4]] for r in rows])
# one scale: [x_px, y_px] = k * [x, y] + [ox, oy]
M = np.zeros((2 * len(rows), 3)); b = np.zeros(2 * len(rows))
M[0::2, 0] = A[:, 0]; M[0::2, 1] = 1; M[1::2, 0] = A[:, 1]; M[1::2, 2] = 1; b[0::2] = B[:, 0]; b[1::2] = B[:, 1]
(k, ox, oy), *_ = np.linalg.lstsq(M, b, rcond=None)
res = np.sqrt(((np.c_[ox + k * A[:, 0], oy + k * A[:, 1]] - B) ** 2).sum(1))
# separate scales
kx, oxx = np.polyfit(A[:, 0], B[:, 0], 1); ky, oyy = np.polyfit(A[:, 1], B[:, 1], 1)
res2 = np.sqrt(((np.c_[oxx + kx * A[:, 0], oyy + ky * A[:, 1]] - B) ** 2).sum(1))
worst = sorted(zip(res, [r[0] for r in rows]), reverse=True)[:5]
R = {'image': img_path, 'points': len(rows), 'k_px_per_mm': round(k, 4), 'origin_px': [round(ox, 2), round(oy, 2)],
     'rms_px': round(float(np.sqrt((res ** 2).mean())), 2), 'mean_px': round(float(res.mean()), 2), 'rms_mm': round(float(np.sqrt((res ** 2).mean()) / k), 2),
     'max_px': round(float(res.max()), 2), 'worst': [[w[1], round(float(w[0]) / k, 2)] for w in worst],
     'separate_scales': {'kx': round(kx, 4), 'ky': round(ky, 4), 'origin_px': [round(oxx, 2), round(oyy, 2)], 'rms_px': round(float(np.sqrt((res2 ** 2).mean())), 2),
                         'rms_mm': round(float(np.sqrt((res2 ** 2).mean()) / kx), 2)},
     'detected': [[r[0], round(r[3], 1), round(r[4], 1)] for r in rows]}
json.dump(R, open(out, 'w'), indent=1); print(json.dumps({k_: v for k_, v in R.items() if k_ != 'detected'}))
