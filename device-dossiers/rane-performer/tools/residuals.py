"""Per-point reprojection errors for a points.json (same solve as ../../tools/solve_camera.py), optional outlier drop.
usage: python3 -I residuals.py <dossier.json> <points.json> [--drop px] [--draw out.jpg] [--fmax k]
--fmax k: search focal lengths only up to k x image width (a flat top view leaves the focal free; a far camera falls
  outside the viewer's far plane) and print the viewer query of that solve.
--drop px: rewrite points.json without points whose error exceeds px (one pass, then re-solve and print)."""
import sys, json, math
import numpy as np, cv2
a = sys.argv[1:]; d = json.load(open(a[0])); P = json.load(open(a[1]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']; C = {c['id']: c for c in d['top_panel']['controls']}
def objpt(p):
    if 'id' in p: c = C[p['id']]; return [c['x'] - W / 2, TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0), c['y'] - D / 2]
    if 'corner' in p: x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; return [x - W / 2, TOP, y - D / 2]
    x, h, y = p['xyz']; return [x - W / 2, h, y - D / 2]
FMAX = float(a[a.index('--fmax') + 1]) if '--fmax' in a else 40
def solve(pts):
    obj = np.array([objpt(p) for p in pts], np.float64); img = np.array([p['px'] for p in pts], np.float64); w, h = P['size']; best = None
    for f in np.geomspace(0.5 * w, FMAX * w, 400):
        K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
        if not ok: continue
        pr, _ = cv2.projectPoints(obj, rv, tv, K, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
        if best is None or e.mean() < best[0]: best = (e.mean(), f, e, pr.reshape(-1, 2), rv, tv)
    return best
m, f, e, pr, rv, tv = solve(P['points'])
print(f'mean {m:.2f} px, median {np.median(e):.2f}, max {e.max():.2f}, f {f:.0f}, n {len(e)}')
for p, ei in sorted(zip(P['points'], e), key=lambda t: -t[1])[:8]: print(f"  {p.get('id') or p.get('corner') or p.get('xyz')}: {ei:.2f}")
if '--drop' in a:
    lim = float(a[a.index('--drop') + 1]); P['points'] = [p for p, ei in zip(P['points'], e) if ei <= lim]; json.dump(P, open(a[1], 'w'), indent=1)
    m, f, e, pr, rv, tv = solve(P['points']); print(f'after drop: mean {m:.2f} px, median {np.median(e):.2f}, max {e.max():.2f}, n {len(e)}')
if '--draw' in a:
    im = cv2.imread(P['image']) if not P['image'].endswith('.png') else cv2.cvtColor(cv2.imread(P['image'], cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2BGR)
    for p, q in zip(P['points'], pr):
        cv2.circle(im, tuple(int(v) for v in p['px']), 5, (0, 255, 255), 2); cv2.line(im, tuple(int(v) for v in p['px']), tuple(int(v) for v in q), (255, 0, 255), 2)
    cv2.imwrite(a[a.index('--draw') + 1], im)
if '--fmax' in a:
    w, h = P['size']; R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
    look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
    print(json.dumps({'image': P['image'], 'size': [w, h], 'reprojection_px': round(float(m), 2), 'points': len(e), 'focal_px': round(float(f), 1),
                      'query': f"view=persp&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}"}))
