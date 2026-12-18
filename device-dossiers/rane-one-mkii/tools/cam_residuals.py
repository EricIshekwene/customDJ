"""Per-point reprojection residuals for a solve_camera.py points file (same model: focal searched, centre principal point).
usage: python3 -I tools/cam_residuals.py <dossier.json> <points.json>"""
import json, sys, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img, names = [], [], []
for p in P['points']:
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); names.append(p['corner'])
    else:
        x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); names.append(str(p['xyz']))
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
    if best is None or e.mean() < best[0]: best = (e.mean(), f, pr.reshape(-1, 2), e)
print('mean %.2f px, focal %.0f' % (best[0], best[1]))
for n, q, p, e in zip(names, img, best[2], best[3]): print('%-28s img %s model %s err %.1f' % (n, q, p.round(1), e))
