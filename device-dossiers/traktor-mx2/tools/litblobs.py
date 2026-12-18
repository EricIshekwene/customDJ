"""Lit (saturated, bright) blobs in the top render: centroid, bbox (mm) and mean colour."""
import sys, json, numpy as np, cv2
from PIL import Image
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
im = np.array(Image.open(sys.argv[1]).convert('RGB'))
hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
m = ((hsv[..., 1] > 110) & (hsv[..., 2] > 90)).astype(np.uint8)
k = int(sys.argv[3]) if len(sys.argv) > 3 else 5
md = cv2.dilate(m, np.ones((k, k), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(md)
out = []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 40: continue
    sel = (lab == i) & (m > 0)
    ys, xs = np.nonzero(sel)
    if len(xs) < 10: continue
    col = im[sel].mean(0).astype(int)
    out.append({'cx': round((xs.mean() - X0) / S, 2), 'cy': round((ys.mean() - Y0) / S, 2), 'x0': round((xs.min() - X0) / S, 2), 'x1': round((xs.max() - X0) / S, 2),
                'y0': round((ys.min() - Y0) / S, 2), 'y1': round((ys.max() - Y0) / S, 2), 'n': int(len(xs)), 'rgb': '#%02x%02x%02x' % tuple(col)})
out.sort(key=lambda r: (round(r['cy'] / 4), r['cx']))
json.dump(out, open(sys.argv[2], 'w'), indent=0)
for r in out: print(r['cx'], r['cy'], r['x0'], r['x1'], r['y0'], r['y1'], r['n'], r['rgb'])
print(len(out))
