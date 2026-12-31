# cam_resid.py <dossier> <points.json>: same solve as tools/solve_camera.py, printing each point's residual (px)
import sys, json
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img, names = [], [], []
for p in P['points']:
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0)
        obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); names.append(p['corner'])
    else:
        x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); names.append('xyz%s' % p['xyz'])
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
    ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
    if best is None or e.mean() < best[0]: best = (e.mean(), f, e, pr.reshape(-1, 2))
print('mean', round(best[0], 2), 'f', round(best[1], 1))
for n, e, q, m in zip(names, best[2], best[3], img): print(f'  {n:28s} {e:7.2f}  proj {q[0]:8.1f} {q[1]:8.1f}  meas {m[0]:8.1f} {m[1]:8.1f}')
