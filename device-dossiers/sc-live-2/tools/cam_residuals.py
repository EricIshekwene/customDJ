# copied from the sibling sc-live-4 (same tool, unchanged)
"""Per-point residuals for a camera solve (same model as ../tools/solve_camera.py), to find bad picks.
usage: python3 -I tools/cam_residuals.py dossier.json points.json [drop_id ...]"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); drop = set(sys.argv[3:])
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img, names = [], [], []
for i, p in enumerate(P['points']):
    nm = p.get('id') or p.get('corner') or f"xyz{i}"
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0) + (c.get('base_z') or 0)
        obj.append([c['x'] - W / 2, h, c['y'] - D / 2])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2])
    img.append(p['px']); names.append(nm)
obj = np.array(obj, float); img = np.array(img, float); w, h = P['size']; best = None
use = np.array([n not in drop for n in names])
for f in np.geomspace(0.5 * w, 40 * w, 400):
    K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj[use], img[use], K, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
    if best is None or e[use].mean() < best[0]: best = (e[use].mean(), f, e, pr.reshape(-1, 2))
print('mean', round(best[0], 2), 'f', round(best[1], 1))
for n, e, p, q in zip(names, best[2], best[3], img): print(f'{n:22s} {e:6.2f}  proj {p[0]:7.1f},{p[1]:7.1f}  picked {q[0]:.0f},{q[1]:.0f}' + ('  (not used)' if n in drop else ''))
