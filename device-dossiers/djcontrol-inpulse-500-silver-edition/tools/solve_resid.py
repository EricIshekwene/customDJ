"""Same camera model as ../../tools/solve_camera.py (focal searched, principal point at the image centre), but prints the
residual of every point in px and in mm on the top face, so each control can be checked against its dossier position.
usage: python3 -I tools/solve_resid.py <dossier.json> <points.json> [--drop id,id]"""
import json, math, sys
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
drop = set(sys.argv[sys.argv.index('--drop') + 1].split(',')) if '--drop' in sys.argv else set()
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img, names = [], [], []
for p in P['points']:
    if p.get('id') in drop or p.get('corner') in drop: continue
    if 'id' in p:
        c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0)
        obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); names.append(p['corner'])
    else:
        x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); names.append(p.get('name', 'xyz'))
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
    ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); err = float(np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)).mean())
    if best is None or err < best[0]: best = (err, f, rv, tv, Kc)
err, f, rv, tv, Kc = best; R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel()
pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); pr = pr.reshape(-1, 2)
# local px per mm near each point: project +1 mm in x
for n, o, ip, pp in zip(names, obj, img, pr):
    q, _ = cv2.projectPoints(np.array([o + [1, 0, 0]]), rv, tv, Kc, None); k = np.linalg.norm(q.reshape(2) - pp)
    dx, dy = ip - pp
    print(f"{n:26s} resid {dx:+6.2f} {dy:+6.2f} px = {dx/k:+5.2f} {dy/k:+5.2f} mm")
fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0]); look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
behind = int(((R @ obj.T + tv).T[:, 2] <= 0).sum())
q = f"view=persp&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}"
print(json.dumps({'image': P['image'], 'size': [w, h], 'reprojection_px': round(err, 2), 'points': len(obj), 'focal_px': round(f, 1), 'behind_camera': behind, 'query': q}))
