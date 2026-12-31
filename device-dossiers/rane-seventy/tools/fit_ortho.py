"""Fit scale + offset (no rotation, no perspective) of the maker's near-orthographic top render to the dossier,
using the centroids of the lit (saturated) keys and pads, which stand only 2-2.5 mm above the plate.
usage: python3 -I tools/fit_ortho.py dossier.json <image> <px_per_mm guess> <ox,oy guess>
Prints the fitted scale/origin, the mean and max residual in px and mm, and the viewer query for view=top."""
import sys, json
import numpy as np, cv2
d = json.load(open(sys.argv[1])); im = cv2.imread(sys.argv[2]); S0 = float(sys.argv[3]); OX0, OY0 = map(float, sys.argv[4].split(','))
W, D = d['top_panel']['size_mm']
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
m = ((hsv[..., 1] > 90) & (hsv[..., 2] > 150)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
ctr = [c for c in d['top_panel']['controls'] if c['type'] in ('button', 'performance_pad') and c.get('w')]
pairs = []
for c in ctr:
    px, py = OX0 + c['x'] * S0, OY0 + c['y'] * S0; best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 0.35 * c['w'] * c['d'] * S0 * S0: continue
        dd = np.hypot(cen[i][0] - px, cen[i][1] - py)
        if dd < 3.0 * S0 and (best is None or dd < best[0]): best = (dd, cen[i])
    if best: pairs.append((c['id'], c['x'], c['y'], best[1][0], best[1][1]))
P = np.array([[p[1], p[2], p[3], p[4]] for p in pairs])
# least squares: u = s*x + ox, v = s*y + oy
A = np.zeros((2 * len(P), 3)); b = np.zeros(2 * len(P))
A[0::2, 0] = P[:, 0]; A[0::2, 1] = 1; b[0::2] = P[:, 2]
A[1::2, 0] = P[:, 1]; A[1::2, 2] = 1; b[1::2] = P[:, 3]
s, ox, oy = np.linalg.lstsq(A, b, rcond=None)[0]
res = np.hypot(s * P[:, 0] + ox - P[:, 2], s * P[:, 1] + oy - P[:, 3])
h, w = im.shape[:2]
cx = (w / 2 - ox) / s - W / 2; cz = (h / 2 - oy) / s - D / 2
print(json.dumps({'image': sys.argv[2], 'points': len(P), 'px_per_mm': round(s, 4), 'origin_px': [round(ox, 1), round(oy, 1)],
                  'mean_px': round(float(res.mean()), 2), 'max_px': round(float(res.max()), 2), 'mean_mm': round(float(res.mean() / s), 2), 'max_mm': round(float(res.max() / s), 2),
                  'worst': [pairs[i][0] for i in np.argsort(-res)[:4]],
                  'query': f"view=top&shot=1&w={w / s:.1f}&cx={cx:.2f}&cz={cz:.2f}"}))
