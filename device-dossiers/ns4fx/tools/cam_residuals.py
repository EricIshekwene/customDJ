"""Per-point reprojection residuals for a solve_camera.py points file (same model as solve_camera.py).
usage: python3 -I cam_residuals.py <dossier.json> <points.json> <focal_px>"""
import sys, json, numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); f = float(sys.argv[3])
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}; obj, img, lab = [], [], []
for p in P['points']:
    if 'id' in p: c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); lab.append(p['id'])
    elif 'corner' in p: x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); lab.append(p['corner'])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); lab.append(str(p['xyz']))
    img.append(p['px'])
obj = np.array(obj, float); img = np.array(img, float); w, h = P['size']
K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
pr, _ = cv2.projectPoints(obj, rv, tv, K, None); pr = pr.reshape(-1, 2)
for l, a, b in zip(lab, img, pr): print(f'{l:28s} img {a[0]:7.1f},{a[1]:7.1f}  model {b[0]:7.1f},{b[1]:7.1f}  err {np.hypot(*(a-b)):5.2f}')
