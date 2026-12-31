"""Camera solve for a near top-down photo, kept above the desk: like ../tools/solve_camera.py (focal searched, principal
point at the image centre) but every solve starts from a camera straight above the unit (useExtrinsicGuess), and any
solve with the camera below the desk or points behind it is rejected.
usage: python3 -I tools/solve_above.py <dossier.json> <points.json>"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}; obj, img = [], []
for p in P['points']:
    if 'id' in p: c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2])
    elif 'corner' in p: x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2])
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']; best = None
R0 = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], np.float64); rv0, _ = cv2.Rodrigues(R0)
for f in np.geomspace(0.5 * w, 40 * w, 400):
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); span = np.ptp(img[:, 0]) or w; dist = f * (np.ptp(obj[:, 0]) or W) / span
    tv0 = np.array([[0.0], [0.0], [dist + TOP]])
    ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, rv0.copy(), tv0.copy(), useExtrinsicGuess=True, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: continue
    R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); depth = (R @ obj.T + tv).T[:, 2]
    if pos[1] <= TOP or (depth <= 0).any(): continue
    pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); err = float(np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)).mean())
    if best is None or err < best[0]: best = (err, f, rv, tv)
err, f, rv, tv = best; R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
q = f"view=persp&shot=1&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}"
print(json.dumps({'image': P['image'], 'size': [w, h], 'reprojection_px': round(err, 2), 'points': len(obj), 'focal_px': round(f, 1), 'camera_above_desk_mm': round(float(pos[1]), 1), 'query': q}))
