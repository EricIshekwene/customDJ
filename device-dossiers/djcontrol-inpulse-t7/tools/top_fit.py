# Maker top render (near-orthographic): fit scale and offset only between the dossier layout and independent
# detections on the image (automatic key/pad boxes from tools/find_rects.py plus the four body corners).
# usage: python3 -I tools/top_fit.py dossier.json work/rects_px.json
import sys, json, math
import numpy as np
d = json.load(open(sys.argv[1])); R = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']
K0, X0, Y0 = 2.4087, 114.05, 218.5
C = [c for c in d['top_panel']['controls'] if c['type'] in ('button', 'performance_pad') and c.get('w')]
mm, px = [], []
for r in R:
    x0, y0, x1, y1 = r['box']; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; X, Y = (cx - X0) / K0, (cy - Y0) / K0
    c = min(C, key=lambda c: math.hypot(c['x'] - X, c['y'] - Y)); dd = math.hypot(c['x'] - X, c['y'] - Y)
    if dd < 3.0: mm.append([c['x'], c['y']]); px.append([cx, cy])
for (x, y), (u, v) in zip([[0, 0], [W, 0], [W, D], [0, D]], [[114.05, 218.5], [1684.5, 218.5], [1684.5, 982.2], [114.05, 982.2]]): mm.append([x, y]); px.append([u, v])
mm, px = np.array(mm), np.array(px); n = len(mm)
A = np.zeros((2 * n, 3)); b = np.zeros(2 * n); A[0::2, 0] = mm[:, 0]; A[0::2, 1] = 1; A[1::2, 0] = mm[:, 1]; A[1::2, 2] = 1; b[0::2] = px[:, 0]; b[1::2] = px[:, 1]
k, ox, oy = np.linalg.lstsq(A, b, rcond=None)[0]; res = A @ np.array([k, ox, oy]) - b; e = np.hypot(res[0::2], res[1::2])
print(json.dumps({'points': int(n), 'scale_px_per_mm': round(k, 4), 'origin_px': [round(ox, 2), round(oy, 2)], 'rms_px': round(float(np.sqrt((e ** 2).mean())), 2),
                  'rms_mm': round(float(np.sqrt((e ** 2).mean()) / k), 2), 'max_px': round(float(e.max()), 2), 'query_1500': 'view=top&w=%.1f&cx=%.2f&cz=%.2f' % (1800 / k, (900 - ox) / k - W / 2, (600 - oy) / k - D / 2)}))
