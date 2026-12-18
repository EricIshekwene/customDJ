"""Find the pixel centroid of lit keys and pads near their expected place in an image (for solve_camera points).
usage: python3 -I tools/blob_points.py <image> <px_per_mm> <ox,oy> <out.json> id1 id2 ...
The expected place comes from a rough scale/origin; the centroid itself is measured on the image (bright pixels
in a window of +-0.8 x the part size), so the solved camera is checked against what the image shows."""
import sys, json
import numpy as np
from PIL import Image
img, k, o, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]; ox, oy = map(float, o.split(','))
ids = sys.argv[5:]; d = json.load(open('dossier.json')); C = {c['id']: c for c in d['top_panel']['controls']}
im = np.asarray(Image.open(img).convert('RGB')).astype(float); lum = im.mean(2)
pts = []
for i in ids:
    c = C[i]; w = c.get('w', c.get('dia', 10)); dd = c.get('d', c.get('dia', 10))
    cx, cy = ox + c['x'] * k, oy + c['y'] * k; hw, hd = 0.8 * w * k, 0.8 * dd * k
    x0, x1, y0, y1 = int(cx - hw), int(cx + hw), int(cy - hd), int(cy + hd); win = lum[y0:y1, x0:x1]
    thr = 0.5 * (np.percentile(win, 10) + np.percentile(win, 99)); m = win >= thr; ys, xs = np.nonzero(m)
    px = [round(float(xs.mean() + x0), 1), round(float(ys.mean() + y0), 1)]
    pts.append({'id': i, 'px': px, 'at': 'cap', 'expected': [round(cx, 1), round(cy, 1)]})
w, h = Image.open(img).size
json.dump({'image': img, 'size': [w, h], 'points': pts}, open(out, 'w'), indent=1); print(len(pts), 'points ->', out)
for p in pts: print(p['id'], p['px'], p['expected'])
