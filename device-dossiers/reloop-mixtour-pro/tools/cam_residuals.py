"""Per-point residuals for a solve_camera.py points file (same model: principal point at the image centre,
focal searched), plus an optional search over a principal-point offset.
usage: python3 -I cam_residuals.py <dossier.json> <points.json> [--pp]"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); free_pp = '--pp' in sys.argv
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}; obj, img, names = [], [], []
for p in P['points']:
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); names.append('xyz%s' % p['xyz'])
    img.append(p['px'])
obj = np.array(obj, float); img = np.array(img, float); w, h = P['size']
def solve(cx, cy):
    best = None
    for f in np.geomspace(0.5 * w, 40 * w, 300):
        K = np.array([[f, 0, cx], [0, f, cy], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
        if not ok: continue
        pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
        if best is None or e.mean() < best[0]: best = (e.mean(), f, rv, tv, e, pr.reshape(-1, 2))
    return best
b = solve(w / 2, h / 2); print('centre pp: mean %.2f px, f %.0f' % (b[0], b[1]))
for n, e, p, q in zip(names, b[4], img, b[5]): print('  %-28s %5.2f px   img %s  proj %s' % (n, e, p.round(1).tolist(), q.round(1).tolist()))
R, _ = cv2.Rodrigues(b[2]); pos = (-R.T @ b[3]).ravel(); print('  camera pos (three.js mm)', pos.round(1).tolist(), 'in front of points:', bool(((R @ obj.T + b[3]).T[:, 2] > 0).all()))
if free_pp:
    res = min(((solve(w / 2 + dx, h / 2 + dy)[0], dx, dy) for dx in range(-150, 151, 30) for dy in range(-150, 151, 30)))
    print('best pp offset', res[1:], 'mean %.2f px' % res[0])
