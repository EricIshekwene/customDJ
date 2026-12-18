"""Match saturated colour blobs in an image to top controls, given a rough top-view mapping px = (x*k+ox, y*k+oy).
usage: python3 -I tools/match_blobs.py dossier.json image k ox oy smin amin maxdist_px [id_filter_substrings,...]
Prints point entries {"id":..,"at":"cap","px":[..]} for solve_camera.py."""
import sys, json, cv2, numpy as np
d = json.load(open(sys.argv[1])); img = cv2.imread(sys.argv[2]) if not sys.argv[2].endswith('.webp') else cv2.imread(sys.argv[2])
k, ox, oy = map(float, sys.argv[3:6]); smin, amin, md = int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8])
filt = sys.argv[9].split(',') if len(sys.argv) > 9 else None
h = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); m = ((h[..., 1] > smin) & (h[..., 2] > 90)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, l, st, cen = cv2.connectedComponentsWithStats(m)
ctl = [c for c in d['top_panel']['controls'] if (not filt or any(f in c['id'] for f in filt))]
used = {}
for i in range(1, n):
    if st[i, 4] < amin: continue
    cx, cy = cen[i]
    best = min(ctl, key=lambda c: (c['x'] * k + ox - cx) ** 2 + (c['y'] * k + oy - cy) ** 2)
    dist = ((best['x'] * k + ox - cx) ** 2 + (best['y'] * k + oy - cy) ** 2) ** .5
    if dist > md: continue
    if best['id'] in used and used[best['id']][1] > st[i, 4]: continue
    used[best['id']] = ([round(cx, 1), round(cy, 1)], st[i, 4], round(dist, 1))
for cid, (px, a, dist) in sorted(used.items()):
    print(json.dumps({'id': cid, 'at': 'cap', 'px': px}) + ',', '# area', a, 'dist', dist, file=sys.stdout)
