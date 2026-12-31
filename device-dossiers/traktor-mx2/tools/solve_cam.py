"""solve_cam.py dossier.json points.json: same inputs and output as ../../tools/solve_camera.py, but it tries several PnP
solvers per focal length and rejects poses with the camera under the desk or any point behind the camera (the planar
mirror solution that the plain iterative solve fell into on the maker 3/4 render). Also prints per-point errors."""
import sys, json, math, numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img, names = [], [], []
for p in P['points']:
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); names.append(p['corner'])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); names.append(p.get('name', 'xyz'))
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 300):
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
    for flag in (cv2.SOLVEPNP_SQPNP, cv2.SOLVEPNP_EPNP, cv2.SOLVEPNP_ITERATIVE):
        try: ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, flags=flag)
        except cv2.error: continue
        if not ok: continue
        rv, tv = cv2.solvePnPRefineLM(obj, img, Kc, None, rv, tv)
        R, _ = cv2.Rodrigues(rv); cam = (R @ obj.T + tv).T; pos = (-R.T @ tv).ravel()
        if (cam[:, 2] <= 0).any() or pos[1] <= 0: continue
        pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)); err = float(e.mean())
        if best is None or err < best[0]: best = (err, f, rv, tv, e)
err, f, rv, tv, e = best; R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
q = f"view=persp&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}"
for n, v in zip(names, e): print(f'  {n:28s} {v:6.2f} px', file=sys.stderr)
print(json.dumps({'image': P['image'], 'size': [w, h], 'reprojection_px': round(err, 2), 'max_px': round(float(e.max()), 2), 'points': len(obj), 'focal_px': round(f, 1),
                  'camera_distance_mm': round(float(np.linalg.norm(pos)), 0), 'query': q}))
