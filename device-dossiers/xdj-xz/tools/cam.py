"""Camera tools on top of ../tools/solve_camera.py's model (same world frame: x - W/2, height, y - D/2).
usage:
  python3 -I cam.py solve <dossier> <points.json>                      # per-point residuals, writes <points>.cam.json
  python3 -I cam.py plane <points.cam.json> x=<mm>|y=<mm>|z=<mm> u,v [u,v ...]   # intersect image rays with a plane: prints x, y(panel), z(height)
  python3 -I cam.py project <points.cam.json> x,y,z [x,y,z ...]           # panel x, panel y, height -> image px"""
import sys, json, math
import numpy as np, cv2

def load_pts(dpath, ppath):
    d = json.load(open(dpath)); P = json.load(open(ppath)); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
    C = {c['id']: c for c in d['top_panel']['controls']}; obj, img, names = [], [], []
    for p in P['points']:
        if 'id' in p:
            c = C[p['id']]; h = TOP + (c.get('base_z') or 0) + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0)
            obj.append([c['x'] - W / 2, h, c['y'] - D / 2]); names.append(p['id'])
        elif 'corner' in p:
            x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2]); names.append(p['corner'])
        else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2]); names.append(p.get('name', 'xyz %s' % p['xyz']))
        img.append(p['px'])
    return d, P, W, D, np.array(obj, np.float64), np.array(img, np.float64), names

def solve(dpath, ppath):
    d, P, W, D, obj, img, names = load_pts(dpath, ppath); w, h = P['size']; best = None
    for f in np.geomspace(0.5 * w, 60 * w, 500):
        Kc = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]])
        ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, flags=cv2.SOLVEPNP_ITERATIVE)
        if not ok: continue
        pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1))
        if best is None or e.mean() < best[0]: best = (e.mean(), f, rv, tv, e)
    err, f, rv, tv, e = best; cx, cy = w / 2, h / 2
    if '--pp' in sys.argv:   # also fit the principal point (retailer images are often cropped renders)
        Kc0 = np.array([[f, 0, cx], [0, f, cy], [0, 0, 1]])
        fl = cv2.CALIB_USE_INTRINSIC_GUESS | cv2.CALIB_FIX_ASPECT_RATIO | cv2.CALIB_ZERO_TANGENT_DIST | cv2.CALIB_FIX_K1 | cv2.CALIB_FIX_K2 | cv2.CALIB_FIX_K3
        rms, Kc1, dist, rvs, tvs = cv2.calibrateCamera([obj.astype(np.float32)], [img.astype(np.float32)], (w, h), Kc0, np.zeros(5), flags=fl)
        f, cx, cy = Kc1[0, 0], Kc1[0, 2], Kc1[1, 2]
        Kc = np.array([[f, 0, cx], [0, f, cy], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(obj, img, Kc, None, flags=cv2.SOLVEPNP_ITERATIVE)
        pr, _ = cv2.projectPoints(obj, rv, tv, Kc, None); e = np.sqrt(((pr.reshape(-1, 2) - img) ** 2).sum(1)); err = e.mean()
        print(f'  principal point {cx:.1f},{cy:.1f} (centre {w / 2},{h / 2})')
    for n, ee in sorted(zip(names, e), key=lambda t: -t[1])[:12]: print(f'  {n:40s} {ee:7.2f} px')
    R, _ = cv2.Rodrigues(rv); pos = (-R.T @ tv).ravel(); fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
    look = pos + fwd * np.linalg.norm(pos); fov = math.degrees(2 * math.atan(h / 2 / f))
    q = f"view=persp&fov={fov:.3f}&pos={pos[0]:.1f},{pos[1]:.1f},{pos[2]:.1f}&look={look[0]:.1f},{look[1]:.1f},{look[2]:.1f}&up={up[0]:.3f},{up[1]:.3f},{up[2]:.3f}"
    out = {'image': P['image'], 'size': [w, h], 'W': W, 'D': D, 'f': f, 'cx': cx, 'cy': cy, 'rvec': rv.ravel().tolist(), 'tvec': tv.ravel().tolist(), 'reprojection_px': round(float(err), 2),
           'median_px': round(float(np.median(e)), 2), 'points': len(obj), 'query': q}
    json.dump(out, open(ppath.replace('.json', '.cam.json'), 'w'), indent=1); print(json.dumps({k: out[k] for k in ['reprojection_px', 'median_px', 'points', 'query']}))

def cam(cpath):
    c = json.load(open(cpath)); w, h = c['size']; Kc = np.array([[c['f'], 0, c.get('cx', w / 2)], [0, c['f'], c.get('cy', h / 2)], [0, 0, 1]]); R, _ = cv2.Rodrigues(np.array(c['rvec'])); t = np.array(c['tvec'])
    return c, Kc, R, t

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'solve': solve(a[1], a[2])
    elif a[0] == 'plane':
        c, Kc, R, t = cam(a[1]); ax, val = a[2].split('='); val = float(val); W, D = c['W'], c['D']
        o = (-R.T @ t).ravel()
        for s in a[3:]:
            u, v = map(float, s.split(',')); dvec = R.T @ np.linalg.inv(Kc) @ np.array([u, v, 1.0])
            i = {'x': 0, 'z': 1, 'y': 2}[ax]; target = val - W / 2 if ax == 'x' else val if ax == 'z' else val - D / 2
            k = (target - o[i]) / dvec[i]; p = o + k * dvec
            print(f'px {u:.0f},{v:.0f} -> x {p[0] + W / 2:8.2f}  y {p[2] + D / 2:8.2f}  z {p[1]:7.2f}')
    elif a[0] == 'project':
        c, Kc, R, t = cam(a[1]); W, D = c['W'], c['D']
        for s in a[2:]:
            x, y, z = map(float, s.split(',')); pr, _ = cv2.projectPoints(np.array([[x - W / 2, z, y - D / 2]]), cv2.Rodrigues(R)[0], t, Kc, None)
            print(s, '->', np.round(pr.ravel(), 1).tolist())
