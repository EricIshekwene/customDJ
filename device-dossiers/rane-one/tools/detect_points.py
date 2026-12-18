"""Make a points file for ../tools/solve_camera.py from a photo of the top: a first homography from the four top-face
corners (picked by eye on gridded zooms), then each key / pad is found as the bright blob nearest its predicted centre.

usage: python3 -I tools/detect_points.py <dossier.json> <image> <out_points.json> --corners x,y x,y x,y x,y [--min-v 150] [--types button,performance_pad]
  corners: rear-left, rear-right, front-right, front-left (image px of the top-face corners).
Reads the image only through OpenCV; nothing from raw/ is run."""
import sys, json
import numpy as np, cv2

a = sys.argv[1:]; d = json.load(open(a[0])); img_path, out = a[1], a[2]
i = a.index('--corners'); dst = np.float32([list(map(float, s.split(','))) for s in a[i + 1:i + 5]])
minv = float(a[a.index('--min-v') + 1]) if '--min-v' in a else 150.0
types = a[a.index('--types') + 1].split(',') if '--types' in a else ['button', 'performance_pad']
W, D = d['top_panel']['size_mm']; H = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, D], [0, D]]), dst)
im = cv2.imread(img_path); V = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 2]
def P(x, y): v = H @ np.array([x, y, 1.0]); return v[0] / v[2], v[1] / v[2]
pts = []
for c in d['top_panel']['controls']:
    if c['type'] not in types or c.get('w', 0) > 22: continue
    px, py = P(c['x'], c['y']); s = abs(P(c['x'] + 1, c['y'])[0] - px)  # px per mm here
    half = int((max(c.get('w', 0), c.get('d', 0)) / 2 + 2.0) * s) + 2
    x0, y0 = int(px) - half, int(py) - half; win = V[y0:y0 + 2 * half, x0:x0 + 2 * half]
    if win.size == 0: continue
    mask = (win >= max(minv, np.percentile(win, 60))).astype(np.uint8)
    n, lab, st, ce = cv2.connectedComponentsWithStats(mask, 8)
    exp_area = c.get('w', 10) * c.get('d', 10) * s * s
    best = None
    for k in range(1, n):
        ar = st[k, cv2.CC_STAT_AREA]
        if ar < 0.35 * exp_area or ar > 1.8 * exp_area: continue
        dd = (ce[k][0] - half) ** 2 + (ce[k][1] - half) ** 2
        if best is None or dd < best[0]: best = (dd, ce[k][0] + x0, ce[k][1] + y0)
    if best is None or best[0] > (3.5 * s) ** 2: continue
    pts.append({'id': c['id'], 'px': [round(best[1], 2), round(best[2], 2)], 'at': 'cap'})
h, w = V.shape
corners = [{'corner': n_, 'px': [float(x), float(y)]} for n_, (x, y) in zip(['rear_left', 'rear_right', 'front_right', 'front_left'], dst.tolist())]
json.dump({'image': img_path, 'size': [w, h], 'points': pts + corners}, open(out, 'w'), indent=1)
print(len(pts), 'controls found +', len(corners), 'corners ->', out)
