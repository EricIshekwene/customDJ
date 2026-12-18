"""refine.py img points.json out.json [win]: refine rough px of lit controls to the centroid of bright pixels in a window.
points.json: [{"id": ..., "px": [x, y]}, ...] (id = dossier control id)."""
import sys, json, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
P = json.load(open(sys.argv[2])); win = int(sys.argv[4]) if len(sys.argv) > 4 else 14
v = im.max(2); out = []
for p in P:
    x, y = p['px']; x0, y0 = int(x - win), int(y - win); sub = v[y0:y0 + 2 * win, x0:x0 + 2 * win]
    th = max(90, np.percentile(sub, 85)); m = sub > th
    if m.sum() < 5: out.append(p); print(p['id'], 'kept', p['px']); continue
    ys, xs = np.nonzero(m); q = dict(p); q['px'] = [round(x0 + xs.mean(), 1), round(y0 + ys.mean(), 1)]; out.append(q)
    print(p['id'], p['px'], '->', q['px'])
json.dump(out, open(sys.argv[3], 'w'), indent=1)
