"""Orthographic fit of a maker top render: scale and offset only (x and y separately), from the red-lit keys and pads.

usage: python3 -I fit_ortho_top.py <dossier.json> <image> <x0,y0,x1,y1 body px rough> <out.json>
Finds red rims by colour threshold (connected components), matches each to the nearest lit top control after a first
guess from the body corners, fits u = ax*x + bx, v = ay*y + by by least squares, and reports the residuals in px and mm.
Also prints the viewer query for an orthographic top view of the same framing (view=top&w=..&cx=..&cz=..).
"""
import sys, json
import numpy as np, cv2
d = json.load(open(sys.argv[1])); img = cv2.imread(sys.argv[2]); bx0, by0, bx1, by1 = map(float, sys.argv[3].split(','))
W, D = d['top_panel']['size_mm']; H_, W_ = img.shape[:2]
b, g, r = [img[:, :, i].astype(int) for i in range(3)]
red = ((r > 150) & (g < 110) & (b < 120) & (r - g > 80)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(red, 8)
cand = [(st[i, 0] + st[i, 2] / 2, st[i, 1] + st[i, 3] / 2, st[i, 2], st[i, 3]) for i in range(1, n) if st[i, 4] > 20 and st[i, 2] > 8 and st[i, 3] > 6]
lit = [c for c in d['top_panel']['controls'] if c['type'] in ('performance_pad', 'button') and (c.get('w') or c.get('dia')) and isinstance(c.get('light'), str) and c['light'].startswith('#ff')]
ax, ay = (bx1 - bx0) / W, (by1 - by0) / D
pairs = []
for c in lit:
    u0, v0 = bx0 + ax * c['x'], by0 + ay * c['y']; cw = (c.get('w') or c.get('dia')) * ax
    best = min(cand, key=lambda q: (q[0] - u0) ** 2 + (q[1] - v0) ** 2) if cand else None
    if best and (best[0] - u0) ** 2 + (best[1] - v0) ** 2 < (4 * ax) ** 2 and abs(best[2] - cw) < 0.35 * cw + 4: pairs.append((c['id'], c['x'], c['y'], best[0], best[1]))
P = np.array([p[1:] for p in pairs], float)
A = np.c_[P[:, 0], np.ones(len(P))]; sx = np.linalg.lstsq(A, P[:, 2], rcond=None)[0]
A = np.c_[P[:, 1], np.ones(len(P))]; sy = np.linalg.lstsq(A, P[:, 3], rcond=None)[0]
pu = sx[0] * P[:, 0] + sx[1]; pv = sy[0] * P[:, 1] + sy[1]; e = np.hypot(pu - P[:, 2], pv - P[:, 3])
k = (sx[0] + sy[0]) / 2
w_mm = W_ / sx[0]; cx = (W_ / 2 - sx[1]) / sx[0] - W / 2; cz = (H_ / 2 - sy[1]) / sy[0] - D / 2
out = {'image': sys.argv[2], 'size': [W_, H_], 'points': len(P), 'px_per_mm': [round(sx[0], 4), round(sy[0], 4)], 'origin_px': [round(sx[1], 2), round(sy[1], 2)],
       'xy_scale_ratio': round(sy[0] / sx[0], 5), 'reprojection_px': round(float(e.mean()), 2), 'max_px': round(float(e.max()), 2),
       'reprojection_mm': round(float(e.mean() / k), 2), 'query': f'view=top&w={w_mm:.2f}&cx={cx:.2f}&cz={cz:.2f}',
       'note': 'orthographic fit (scale and offset only); the engine top view uses one scale, so the y scale ratio above adds up to this much error at the front/rear edges',
       'pairs': [[p[0], round(p[3], 1), round(p[4], 1), round(float(ee), 2)] for p, ee in zip(pairs, e)]}
json.dump(out, open(sys.argv[4], 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'pairs'}))
