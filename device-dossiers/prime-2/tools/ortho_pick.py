"""Find round controls in a near-orthographic top image and fit one scale + offset (an orthographic top camera).

usage: python3 -I tools/ortho_pick.py dossier.json <image> <k0> <ox0>,<oy0> <out points.json> [id ...]
  k0, ox0, oy0: a rough start (px per mm, image px of the top face's rear-left corner).
For each listed control (default: knobs, encoders, jogs) a Hough circle is searched within 6 mm of the predicted centre,
with a radius near the control's own; the fit is then repeated with the found centres. Prints the fit, residuals and the
viewer query; writes the points in the solve_camera.py format (px of each centre)."""
import sys, json
import numpy as np, cv2

a = sys.argv[1:]; d = json.load(open(a[0])); img = cv2.imread(a[1]); k0 = float(a[2]); ox0, oy0 = map(float, a[3].split(',')); out = a[4]
W, D = d['top_panel']['size_mm']; C = {c['id']: c for c in d['top_panel']['controls']}
ids = a[5:] or [c['id'] for c in d['top_panel']['controls'] if c['type'] in ('knob', 'encoder', 'jog_wheel') and c.get('dia')]
g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (3, 3), 0)
pts = []
for cid in ids:
    c = C[cid]; px, py = ox0 + k0 * c['x'], oy0 + k0 * c['y']; r = c.get('top_dia') if c['type'] == 'jog_wheel' else c['dia']; r = r / 2 * k0
    m = int(6 * k0 + r * 1.3); x0, y0 = int(max(0, px - m)), int(max(0, py - m)); roi = g[y0:int(py + m), x0:int(px + m)]
    cs = cv2.HoughCircles(roi, cv2.HOUGH_GRADIENT, 1, 5, param1=90, param2=18, minRadius=int(r * 0.85), maxRadius=int(r * 1.15) + 1)
    if cs is None: print('miss', cid); continue
    best = min(cs[0], key=lambda q: np.hypot(q[0] + x0 - px, q[1] + y0 - py))
    pts.append({'id': cid, 'px': [round(float(best[0] + x0), 1), round(float(best[1] + y0), 1)], 'r_px': round(float(best[2]), 1)})
xy = np.array([[C[p['id']]['x'], C[p['id']]['y']] for p in pts]); P = np.array([p['px'] for p in pts])
for it in range(3):
    n = len(xy); A = np.zeros((2 * n, 3)); b = P.reshape(-1); A[0::2, 0] = xy[:, 0]; A[0::2, 1] = 1; A[1::2, 0] = xy[:, 1]; A[1::2, 2] = 1
    sol, *_ = np.linalg.lstsq(A, b, rcond=None); res = np.hypot(*(A @ sol - b).reshape(-1, 2).T)
    keep = res < max(3 * np.median(res), 2.0)
    if keep.all(): break
    for p, kk, rr in zip(pts, keep, res):
        if not kk: print('drop', p['id'], round(float(rr), 1))
    pts = [p for p, kk in zip(pts, keep) if kk]; xy = xy[keep]; P = P[keep]
k, ox, oy = sol; h, w = img.shape[:2]; cx = (w / 2 - ox) / k - W / 2; cz = (h / 2 - oy) / k - D / 2
for p, rr in zip(pts, res): p['res_px'] = round(float(rr), 2)
json.dump({'image': a[1], 'size': [w, h], 'points': pts}, open(out, 'w'), indent=1)
print(json.dumps({'px_per_mm': round(k, 4), 'origin_px': [round(ox, 2), round(oy, 2)], 'points': len(pts), 'mean_px': round(float(res.mean()), 2), 'max_px': round(float(res.max()), 2),
                  'mean_mm': round(float(res.mean() / k), 2), 'query': f'view=top&w={w / k:.1f}&cx={cx:.1f}&cz={cz:.1f}'}))
