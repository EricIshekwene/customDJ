"""Per-point residuals of a camera solve (same model as ../tools/solve_camera.py): python3 -I resid.py dossier.json points.json"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img, lab = [], [], []
for p in P['points']:
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); lab.append(p['id'])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); lab.append(p['corner'])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); lab.append(p.get('label', str(p['xyz'])))
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
    if best is None or e.mean() < best[0]: best = (e.mean(), f, rv, tv, pr.reshape(-1, 2), e)
err, f, rv, tv, pr, e = best
for l, a, b, ee in zip(lab, img, pr, e): print(f'{l:22s} img {a[0]:7.1f} {a[1]:7.1f}  proj {b[0]:7.1f} {b[1]:7.1f}  err {ee:5.1f}')
R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); print('mean', round(err, 2), 'f', round(f, 1), 'cam', pos.round(1), 'dist', round(float(np.linalg.norm(pos)), 1))
if len(sys.argv) > 3:  # project extra 3D points (deck x, height, deck y)
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
    for s in sys.argv[3:]:
        x, hh, y = map(float, s.split(',')); q, _ = cv2.projectPoints(np.array([[x - W / 2, hh, y - D / 2]]), rv, tv, Kc, None); print('project', s, q.ravel().round(1))
