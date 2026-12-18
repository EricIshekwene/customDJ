"""Recover the camera of a photo or render from known control positions, so our model can be rendered from the
same viewpoint and overlaid on it (the likeness proof).

usage: python3 -I solve_camera.py <dossier.json> <points.json>
points.json: {"image": "path", "size": [w, h], "points": [
    {"id": "deck_left.pad1", "px": [x, y]},                 # a top control: its centre on the top face (or on its cap with "at": "cap")
    {"corner": "rear_left", "px": [x, y]},                  # a top-face corner: rear_left, rear_right, front_left, front_right
    {"xyz": [x_mm, z_mm_height, y_mm], "px": [x, y]}  ]}   # any point in panel mm (x, height above desk, y)
Needs 6 or more points spread over the unit. Prints the viewer query (view=persp&fov=..&pos=..&look=..&up=..) and the
reprojection error in px. Focal length is searched; the principal point is the image centre."""
import sys, json, math
import numpy as np, cv2

d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; m = d['body'].get('measured', {})
TOP = m.get('top_face_above_desk_mm', {}).get('v', 40)
tilt = (d['body'].get('engine') or {}).get('top_tilt')
def top_at(y): return TOP if not tilt else tilt['rear_z'] - (tilt['rear_z'] - tilt['front_z']) * y / D
C = {c['id']: c for c in d['top_panel']['controls']}
obj, img = [], []
for p in P['points']:
    if 'id' in p:
        c = C[p['id']]; h = top_at(c['y']) + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0)
        obj.append([c['x'] - W / 2, h, c['y'] - D / 2])
    elif 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, top_at(y), y - D / 2])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2])
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
for f in np.geomspace(0.5 * w, 40 * w, 400):
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
    ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); err = float(np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)).mean())
    if best is None or err < best[0]: best = (err, f, rv, tv)
err, f, rv, tv = best; R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
q = f"view=persp&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}"
print(json.dumps({'image': P['image'], 'size': [w, h], 'reprojection_px': round(err, 2), 'points': len(obj), 'focal_px': round(f, 1), 'query': q}))
