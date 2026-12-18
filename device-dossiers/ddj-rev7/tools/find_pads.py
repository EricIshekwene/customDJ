"""Find the 16 performance-pad centres in an image (colour blobs), match them to the dossier pads and print solve_camera points.
usage: python3 -I find_pads.py <dossier.json> <image> <mode lit|white> x0,y0,x1,y1 (search box px) [min_area]
lit: saturated bright pixels (maker renders, pads lit); white: bright unsaturated pixels (real photo, pads off)."""
import sys, json, itertools
import numpy as np, cv2
d = json.load(open(sys.argv[1])); im = cv2.imread(sys.argv[2]); mode = sys.argv[3]; x0, y0, x1, y1 = map(int, sys.argv[4].split(',')); amin = int(sys.argv[5]) if len(sys.argv) > 5 else 60
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(float); S, V = hsv[..., 1] / 255, hsv[..., 2] / 255
m = ((S > 0.35) & (V > 0.45)) if mode == 'lit' else ((S < 0.18) & (V > 0.78))
mask = np.zeros(m.shape, np.uint8); mask[y0:y1, x0:x1] = m[y0:y1, x0:x1].astype(np.uint8) * 255
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(mask)
blobs = [(cen[i], st[i, 4]) for i in range(1, n) if st[i, 4] >= amin]
blobs.sort(key=lambda b: -b[1]); blobs = blobs[:16]; P = np.array([b[0] for b in blobs], np.float64)
pads = [c for c in d['top_panel']['controls'] if c['type'] == 'performance_pad']; G = np.array([[c['x'], c['y']] for c in pads], np.float64)
print('blobs', len(P), file=sys.stderr)
hull = cv2.convexHull(P.astype(np.float32), returnPoints=False).ravel(); gh = cv2.convexHull(G.astype(np.float32), returnPoints=False).ravel()
best = None
# try every assignment of 4 image hull points to the 4 layout corner pads
gc = G[[i for i in gh]]; corners_g = [gc[np.argmin(gc[:, 0] + gc[:, 1])], gc[np.argmax(gc[:, 0] - gc[:, 1])], gc[np.argmax(gc[:, 0] + gc[:, 1])], gc[np.argmin(gc[:, 0] - gc[:, 1])]]
for combo in itertools.permutations(hull, 4):
    H, _ = cv2.findHomography(np.float32(corners_g), np.float32(P[list(combo)]))
    if H is None: continue
    pr = cv2.perspectiveTransform(G.reshape(-1, 1, 2), H).reshape(-1, 2); D = np.linalg.norm(pr[:, None, :] - P[None, :, :], axis=2)
    a = D.argmin(1); err = D.min(1).mean()
    if len(set(a)) != len(G) or err > 6: continue
    # the grid is symmetric, so mirrored and turned matches fit too: keep the one with the rear row higher in the image
    # and channel 1 to the left (every reference here is shot from the DJ's side)
    rear = G[:, 1] < G[:, 1].mean(); ch1 = G[:, 0] < 366
    if P[a[rear]][:, 1].mean() >= P[a[~rear]][:, 1].mean() or P[a[ch1]][:, 0].mean() >= P[a[~ch1]][:, 0].mean(): continue
    if best is None or err < best[0]: best = (err, a)
err, a = best; print('match error px %.2f' % err, file=sys.stderr)
print(json.dumps([{'id': c['id'], 'at': 'cap', 'px': [round(float(P[a[i]][0]), 1), round(float(P[a[i]][1]), 1)]} for i, c in enumerate(pads)]))
