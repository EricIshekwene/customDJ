"""Per-point reprojection residuals for a points.json (same solve as ../tools/solve_camera.py, xyz points only),
but keeping only solutions with every point in front of the camera (near-top-down shots can otherwise flip to the
mirror solution behind the desk). Prints the viewer query in the same form as solve_camera.py.

usage: python3 -I cam_residuals.py <dossier.json> <points.json> [fixed_focal_px]"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']
obj = np.array([[p['xyz'][0] - W / 2, p['xyz'][1], p['xyz'][2] - D / 2] for p in P['points']], np.float64); img = np.array([p['px'] for p in P['points']], np.float64)
w, h = P['size']; best = None
fs = [float(sys.argv[3])] if len(sys.argv) > 3 else np.geomspace(0.5 * w, 40 * w, 400)
for f in fs:
    Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); sols = []
    for fl in (cv2.SOLVEPNP_ITERATIVE, cv2.SOLVEPNP_SQPNP, cv2.SOLVEPNP_EPNP):
        try: n, rvs, tvs, _ = cv2.solvePnPGeneric(obj, img, Kc, None, flags=fl)
        except cv2.error: continue
        sols += list(zip(rvs, tvs))
    for rv, tv in sols:
        rv, tv = cv2.solvePnPRefineLM(obj, img, Kc, None, rv.copy(), tv.copy())
        R, _ = cv2.Rodrigues(rv)
        if ((R @ obj.T).T + tv.ravel())[:, 2].min() <= 0: continue
        pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
        if best is None or e.mean() < best[0]: best = (e.mean(), f, pr.reshape(-1, 2), e, rv, tv)
m, f, pr, e, rv, tv = best; print(f'mean {m:.2f} px  max {e.max():.2f}  focal {f:.0f}')
for p, q, ee in zip(P['points'], pr, e): print(f"{ee:6.2f}  img {p['px'][0]:7.1f},{p['px'][1]:7.1f}  model {q[0]:7.1f},{q[1]:7.1f}  {p.get('name', '')}")
R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
print(f"view=persp&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}")
