"""Like ../../tools/solve_camera.py, but also searches the principal point (for retailer images re-cropped off-centre).
usage: python3 -I tools/solve_pp.py <dossier.json> <points.json> [range_px] [step_px]
Prints the best principal point (cx, cy), focal and mean error; the reference is then re-cropped round (cx, cy)."""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); rng = float(sys.argv[3]) if len(sys.argv) > 3 else 200; stp = float(sys.argv[4]) if len(sys.argv) > 4 else 10
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']; C = {c['id']: c for c in d['top_panel']['controls']}
obj, img = [], []
for p in P['points']:
    if 'id' in p: c = C[p['id']]; h = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); obj.append([c['x'] - W / 2, h, c['y'] - D / 2])
    elif 'corner' in p: x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2])
    img.append(p['px'])
obj = np.array(obj, np.float64); img = np.array(img, np.float64); w, h = P['size']
def err_at(cx, cy, f):
    K = np.array([[f, 0, cx], [0, f, cy], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok: return 1e9
    pr, _ = cv2.projectPoints(obj, rv, tv, K, None); return float(np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)).mean())
best = (1e9,)
for cx in np.arange(w / 2 - rng, w / 2 + rng + 1, stp):
    for cy in np.arange(h / 2 - rng, h / 2 + rng + 1, stp):
        for f in np.geomspace(0.8 * w, 12 * w, 60):
            e = err_at(cx, cy, f)
            if e < best[0]: best = (e, cx, cy, f)
e, cx, cy, f = best
for f2 in np.geomspace(f / 1.1, f * 1.1, 40):
    for dx in np.arange(-stp, stp + 0.1, stp / 5):
        for dy in np.arange(-stp, stp + 0.1, stp / 5):
            e2 = err_at(cx + dx, cy + dy, f2)
            if e2 < best[0]: best = (e2, cx + dx, cy + dy, f2)
print(json.dumps({'err_px': round(best[0], 2), 'cx': round(best[1], 1), 'cy': round(best[2], 1), 'focal_px': round(best[3], 1), 'centre_err_px': round(err_at(w / 2, h / 2, best[3]), 2)}))
