import sys, json, numpy as np
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
g = np.array(Image.open(sys.argv[1]).convert('L')).astype(int)
F = json.load(open(sys.argv[2])); out = {}
for k, v in F.items():
    if v['hole_dia'] > 22 or v['hole_dia'] < 20: continue
    cx, cy = X0 + v['x'] * S, Y0 + v['y'] * S; R = int(5.2 * S)
    sub = g[int(cy) - R:int(cy) + R, int(cx) - R:int(cx) + R]
    ys, xs = np.nonzero(sub > 140)
    if len(xs) < 20: print(k, 'no pointer'); continue
    dx = xs + int(cx) - R - cx; dy = ys + int(cy) - R - cy
    w = np.hypot(dx, dy); sel = w > 1.0 * S
    ang = np.degrees(np.arctan2(dx[sel].mean(), -dy[sel].mean()))  # 0 = 12 o'clock, + clockwise
    out[k] = round(float(ang), 1); print(k, out[k], 'n', sel.sum(), 'rmax %.1f' % (w.max() / S))
json.dump(out, open(sys.argv[3], 'w'))
