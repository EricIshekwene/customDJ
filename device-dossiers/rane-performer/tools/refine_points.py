"""Find lit key and pad centres in a reference image, for solve_camera.py.
usage: python3 -I refine_points.py <dossier.json> <image> <out_points.json> --seed id=x,y id=x,y ... [--seed-corner name=x,y ...]
       [--sections deck_left,mixer,deck_right] [--types button,performance_pad] [--thr 150] [--max N] [--show out.jpg]
Seeds (4 or more lit keys or pads picked by eye) give a homography of the top plane; every lit key and pad is then
predicted, and its bright blob nearest the prediction is taken as the cap centre ("at": "cap"). Iterates twice, drops
points whose blob moved more than half a key from the prediction, and writes a points.json for solve_camera.py."""
import sys, json
import numpy as np, cv2

a = sys.argv[1:]; d = json.load(open(a[0])); img_path = a[1]; out = a[2]
def opt(k, dflt=None):
    if k not in a: return dflt
    i = a.index(k); vals = []
    for s in a[i + 1:]:
        if s.startswith('--'): break
        vals.append(s)
    return vals
W, D = d['top_panel']['size_mm']; C = {c['id']: c for c in d['top_panel']['controls']}
im = cv2.imread(img_path, cv2.IMREAD_UNCHANGED)
if im.shape[2] == 4: al = im[:, :, 3:4] / 255.0; im = (im[:, :, :3] * al + 255 * (1 - al)).astype(np.uint8)
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); V = hsv[:, :, 2].astype(float); S = hsv[:, :, 1].astype(float)
thr = float((opt('--thr') or ['150'])[0])
seeds = {}
for s in opt('--seed', []):
    k, v = s.split('='); seeds[k] = tuple(map(float, v.split(',')))
corners = {}
for s in opt('--seed-corner', []):
    k, v = s.split('='); corners[k] = tuple(map(float, v.split(',')))
secs = (opt('--sections') or ['deck_left,mixer,deck_right'])[0].split(','); types = (opt('--types') or ['button,performance_pad'])[0].split(',')
def xy(k):
    if k in C: return (C[k]['x'], C[k]['y'])
    return ({'rear_left': (0, 0), 'rear_right': (W, 0), 'front_right': (W, D), 'front_left': (0, D)})[k]
src = [xy(k) for k in seeds] + [xy(k) for k in corners]; dst = list(seeds.values()) + list(corners.values())
H, _ = cv2.findHomography(np.float32(src), np.float32(dst), 0)
cands = [c for c in d['top_panel']['controls'] if c['section'] in secs and c['type'] in types and (c.get('light') or c.get('photo_color')) and c.get('w') and not str(c.get('style', '')).startswith('framed')]  # framed keys: only the frame is lit, the blob is unreliable
def proj(H, x, y): v = H @ np.array([x, y, 1.0]); return v[:2] / v[2]
found = {}
for it in range(3):
    found = {}
    for c in cands:
        p = proj(H, c['x'], c['y']); J = np.array([proj(H, c['x'] + 1, c['y']) - p, proj(H, c['x'], c['y'] + 1) - p]); pxmm = np.sqrt(abs(np.linalg.det(J)))
        r = int(max(c['w'], c['d']) * 0.75 * pxmm) + 3; x0, y0 = int(p[0]) - r, int(p[1]) - r
        if x0 < 0 or y0 < 0 or x0 + 2 * r >= im.shape[1] or y0 + 2 * r >= im.shape[0]: continue
        win = ((V[y0:y0 + 2 * r, x0:x0 + 2 * r] > thr) & ((S[y0:y0 + 2 * r, x0:x0 + 2 * r] > 40) | (V[y0:y0 + 2 * r, x0:x0 + 2 * r] > thr + 40))).astype(np.uint8)
        win = cv2.morphologyEx(win, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        n, lab, st, ce = cv2.connectedComponentsWithStats(win, connectivity=8)
        exp = c['w'] * c['d'] * pxmm * pxmm; best = None
        for i in range(1, n):
            if st[i, 4] < 0.2 * exp or st[i, 4] > 2.2 * exp: continue
            q = ce[i] + [x0, y0]; dist = np.hypot(*(q - p))
            if best is None or dist < best[0]: best = (dist, q)
        if best and best[0] < 0.5 * max(c['w'], c['d']) * pxmm: found[c['id']] = (best[1], c)
    if len(found) >= 6:
        H, _ = cv2.findHomography(np.float32([[c['x'], c['y']] for _, c in found.values()]), np.float32([q for q, _ in found.values()]), cv2.RANSAC, 4.0)
pts = [{'id': k, 'at': 'cap', 'px': [round(float(q[0]), 1), round(float(q[1]), 1)]} for k, (q, c) in found.items()]
for k, v in corners.items(): pts.append({'corner': k, 'px': list(v)})
mx = opt('--max')
if mx:  # keep a spread-out subset
    n = int(mx[0]); pts.sort(key=lambda p: p.get('id', ''))
    if len(pts) > n: step = len(pts) / n; pts = [pts[int(i * step)] for i in range(n)]
h, w = im.shape[:2]
json.dump({'image': img_path, 'size': [w, h], 'points': pts}, open(out, 'w'), indent=1)
print('found', len(found), 'of', len(cands), '->', out)
show = opt('--show')
if show:
    vis = im.copy()
    for c in cands:
        p = proj(H, c['x'], c['y']); cv2.circle(vis, (int(p[0]), int(p[1])), 4, (255, 0, 255), 1)
    for k, (q, c) in found.items(): cv2.drawMarker(vis, (int(q[0]), int(q[1])), (0, 255, 255), cv2.MARKER_CROSS, 10, 2)
    cv2.imwrite(show[0], vis)
