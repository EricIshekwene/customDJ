"""Solve a camera like ../tools/solve_camera.py and print the image px of the four top-face corners (at the top-face height),
for drawing the layout over a perspective photo with ../tools/overlay_layout.py --corners.
usage: python3 -I tools/cam_corners.py dossier.json points.json"""
import sys, json
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}; obj, img = [], []
for p in P['points']:
    if 'id' in p: c = C[p['id']]; obj.append([c['x'] - W / 2, TOP + (c.get('base_z') or 0) + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0), c['y'] - D / 2])
    elif 'corner' in p: x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2])
    img.append(p['px'])
obj = np.array(obj, float); img = np.array(img, float); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = float(np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)).mean())
    if best is None or e < best[0]: best = (e, K, rv, tv)
e, K, rv, tv = best
cor = np.array([[-W / 2, TOP, -D / 2], [W / 2, TOP, -D / 2], [W / 2, TOP, D / 2], [-W / 2, TOP, D / 2]], float)
pr, _ = cv2.projectPoints(cor, rv, tv, K, None)
print(' '.join(f'{x:.1f},{y:.1f}' for x, y in pr.reshape(-1, 2)))
