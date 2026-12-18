"""Per-point reprojection residuals for a solve_camera.py points file (same maths), optionally with the hood points
moved in height, to test the hood height and tilt against a photo.
usage: python3 -I cam_resid.py <dossier.json> <points.json> [dz_for_xyz_points ...]"""
import sys, json
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); dzs = [float(v) for v in sys.argv[3:]] or [0.0]
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
def build(dz):
    obj, img, names = [], [], []
    for p in P['points']:
        if 'id' in p:
            c = C[p['id']]; h = TOP + ((c.get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
        elif 'corner' in p:
            x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); names.append(p['corner'])
        else:
            x, h, y = p['xyz']; obj.append([x - W / 2, h + (dz if h > TOP + 5 else 0), y - D / 2]); names.append(p.get('note', 'xyz'))
        img.append(p['px'])
    return np.array(obj, float), np.array(img, float), names
w, h = P['size']
for dz in dzs:
    obj, img, names = build(dz); best = None
    for f in np.geomspace(0.5 * w, 40 * w, 400):
        K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
        if not ok: continue
        pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
        if best is None or e.mean() < best[0]: best = (e.mean(), f, e)
    print(f"dz {dz:+.1f}: mean {best[0]:.2f} px, f {best[1]:.0f}")
    if len(dzs) == 1:
        for n, e in zip(names, best[2]): print(f"   {n:40s} {e:5.2f}")
