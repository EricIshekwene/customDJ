"""Refine camera points on a maker 3/4 render from the red-lit keys and pads, then write a points file for
../../tools/solve_camera.py.

usage: python3 -I refine_lit_points.py <dossier.json> <seed points.json> <out points.json> [max_match_px]
1. solves a first camera from the seed points (same method as solve_camera.py: focal search + solvePnP),
2. projects every red-lit key and pad (cap top centre) and matches it to the nearest red connected component of similar size,
3. keeps the seed's non-red points (corners, knobs) and every matched red control, re-solves, and repeats once.
"""
import sys, json, math
import numpy as np, cv2
d = json.load(open(sys.argv[1])); seed = json.load(open(sys.argv[2])); out = sys.argv[3]; MM = float(sys.argv[4]) if len(sys.argv) > 4 else 10
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
img = cv2.imread(seed['image']); h, w = img.shape[:2]
b, g, r = [img[:, :, i].astype(int) for i in range(3)]
red = ((r > 140) & (g < 110) & (b < 120) & (r - g > 70)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(red, 8)
comps = [(st[i, 0] + st[i, 2] / 2, st[i, 1] + st[i, 3] / 2, st[i, 2], st[i, 3], st[i, 4]) for i in range(1, n) if st[i, 4] > 12]
def obj(p):
    if 'id' in p:
        c = C[p['id']]; hh = TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0); return [c['x'] - W / 2, hh, c['y'] - D / 2]
    if 'corner' in p:
        x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; return [x - W / 2, TOP, y - D / 2]
    x, hh, y = p['xyz']; return [x - W / 2, hh, y - D / 2]
def solve(pts):
    O = np.array([obj(p) for p in pts], float); I = np.array([p['px'] for p in pts], float); best = None
    for f in np.geomspace(0.5 * w, 40 * w, 300):
        K = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]); ok, rv, tv = cv2.solvePnP(O, I, K, None, flags=cv2.SOLVEPNP_ITERATIVE)
        if not ok: continue
        pr, _ = cv2.projectPoints(O, rv, tv, K, None); e = float(np.sqrt(((pr.reshape(-1, 2) - I) ** 2).sum(1)).mean())
        if best is None or e < best[0]: best = (e, K, rv, tv)
    return best
pts = [p for p in seed['points']]
for it in range(3):
    e, K, rv, tv = solve(pts)
    keep = [p for p in seed['points'] if not ('id' in p and isinstance(C[p['id']].get('light'), str) and C[p['id']]['light'].lower().startswith('#ff'))]
    used = set(); new = []
    for c in d['top_panel']['controls']:
        if not (isinstance(c.get('light'), str) and c['light'].lower().startswith('#ff') and c['type'] in ('performance_pad', 'button')): continue
        p = {'id': c['id'], 'at': 'cap'}; pr, _ = cv2.projectPoints(np.array([obj(p)], float), rv, tv, K, None); u, v = pr.ravel()
        # expected size of the control in px (rough): project a point one width to the right
        sz = c.get('w') or c.get('dia'); q, _ = cv2.projectPoints(np.array([[obj(p)[0] + sz, obj(p)[1], obj(p)[2]]], float), rv, tv, K, None); spx = float(np.hypot(*(q.ravel() - pr.ravel())))
        cand = [(math.hypot(cx - u, cy - v), i, cx, cy, cw) for i, (cx, cy, cw, ch, a) in enumerate(comps) if i not in used]
        if not cand: continue
        dd, i, cx, cy, cw = min(cand)
        if dd < MM and 0.5 * spx < cw < 1.6 * spx + 4: used.add(i); new.append({'id': c['id'], 'at': 'cap', 'px': [round(float(cx), 1), round(float(cy), 1)]})
    pts = keep + new
    print('iteration', it, 'seed/previous error', round(e, 2), 'points', len(pts), '(red matched', len(new), ')')
json.dump({'image': seed['image'], 'size': [w, h], 'points': pts, 'how': 'seed points checked by eye on this image; red keys and pads refined to the centre of their lit rim (tools/refine_lit_points.py)'}, open(out, 'w'), indent=0)
