# copied from the sibling sc-live-4 (same tool, unchanged)
"""Fit an orthographic top camera (one scale, an offset) to picked points and print the viewer query and residuals.
usage: python3 -I tools/ortho_fit.py dossier.json points.json      (same points format as ../tools/solve_camera.py)"""
import sys, json
import numpy as np
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']
C = {c['id']: c for c in d['top_panel']['controls']}; xy, px = [], []
for p in P['points']:
    if 'id' in p: c = C[p['id']]; xy.append([c['x'], c['y']])
    elif 'corner' in p: xy.append([0 if 'left' in p['corner'] else W, 0 if 'rear' in p['corner'] else D])
    else: xy.append([p['xyz'][0], p['xyz'][2]])
    px.append(p['px'])
xy = np.array(xy, float); px = np.array(px, float); n = len(xy)
A = np.zeros((2 * n, 3)); b = px.reshape(-1); A[0::2, 0] = xy[:, 0]; A[0::2, 1] = 1; A[1::2, 0] = xy[:, 1]; A[1::2, 2] = 1
(k, ox, oy), *_ = np.linalg.lstsq(A, b, rcond=None); res = np.hypot(*(A @ [k, ox, oy] - b).reshape(-1, 2).T)
w, h = P['size']; cx = (w / 2 - ox) / k - W / 2; cz = (h / 2 - oy) / k - D / 2
print(json.dumps({'image': P['image'], 'px_per_mm': round(k, 4), 'origin_px': [round(ox, 2), round(oy, 2)], 'reprojection_px': round(float(res.mean()), 2), 'max_px': round(float(res.max()), 2),
                  'points': n, 'query': f'view=top&w={w / k:.1f}&cx={cx:.1f}&cz={cz:.1f}'}))
