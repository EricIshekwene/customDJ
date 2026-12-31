"""Find point features in a top-down image of the unit (pad light bars, the platter ring, white knob rings, LEDs).

usage: python3 -I feat_top.py <image> <json of regions>
regions: {"name": {"box": [x0,y0,x1,y1], "kind": "blob_sat"|"ring_blue"|"ring_white"|"bright"}}
Prints the centre (and for rings the fitted ellipse) of each region in image px."""
import sys, json
import numpy as np, cv2
im = cv2.imread(sys.argv[1]); R = json.loads(sys.argv[2]); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
out = {}
for nm, r in R.items():
    x0, y0, x1, y1 = r['box']; sub = im[y0:y1, x0:x1].astype(int); hs = hsv[y0:y1, x0:x1].astype(int); k = r['kind']
    if k == 'blob_sat': m = (hs[..., 1] > 120) & (hs[..., 2] > 140)
    elif k == 'ring_blue': m = (sub[..., 0] > 180) & (sub[..., 2] < 170) & (sub[..., 0] - sub[..., 2] > 60)
    elif k == 'ring_white': m = (sub.min(2) > r.get('thr', 200))
    else: m = sub.sum(2) > r.get('thr', 600)
    ys, xs = np.nonzero(m)
    if len(xs) < 5: out[nm] = None; continue
    if k.startswith('ring'):
        pts = np.stack([xs + x0, ys + y0], 1).astype(np.float32); (cx, cy), (a, b), ang = cv2.fitEllipse(pts)
        out[nm] = {'c': [round(cx, 1), round(cy, 1)], 'axes': [round(a, 1), round(b, 1)], 'ang': round(ang, 1), 'n': int(len(xs)),
                   'left': [round(float(pts[:, 0].min()), 1)], 'right': [round(float(pts[:, 0].max()), 1)], 'top': [round(float(pts[:, 1].min()), 1)], 'bottom': [round(float(pts[:, 1].max()), 1)]}
    else: out[nm] = {'c': [round(float(xs.mean() + x0), 1), round(float(ys.mean() + y0), 1)], 'n': int(len(xs))}
print(json.dumps(out, indent=0))
