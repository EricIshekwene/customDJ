"""Same solve as ../tools/solve_camera.py (xyz points only) but prints each point's residual and checks that all points are in front of the camera.
usage: python3 -I tools/cam_resid.py <dossier.json> <points.json>"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']
obj = np.array([[p['xyz'][0] - W / 2, p['xyz'][1], p['xyz'][2] - D / 2] for p in P['points']], np.float64); img = np.array([p['px'] for p in P['points']], np.float64)
w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
    if best is None or e.mean() < best[0]: best = (e.mean(), f, rv, tv, e, pr.reshape(-1, 2))
m, f, rv, tv, e, pr = best; R, _ = cv2.Rodrigues(rv); zc = (R @ obj.T + tv).T[:, 2]
for p, ei, q, z in zip(P['points'], e, pr, zc): print('%-28s px %-14s proj %7.1f %7.1f  err %5.2f  depth %7.1f' % (p['xyz'], p['px'], q[0], q[1], ei, z))
print('mean %.2f  max %.2f  f %.1f  behind %d' % (m, e.max(), f, int((zc <= 0).sum())))
