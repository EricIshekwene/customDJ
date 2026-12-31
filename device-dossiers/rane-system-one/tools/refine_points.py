"""Find the centres of lit keys / pads on a straight-down render: start from a rough mm->px map, then take the centroid
of the bright pixels inside a window of the key's size. Writes a solve_camera points file.
usage: python3 -I refine_points.py <dossier.json> <img> <origin_px x,y> <px_per_mm> <out.json> <id> [<id> ...] [--xyz x,h,y=px,py ...]"""
import sys, json
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
d = json.load(open(sys.argv[1])); img = sys.argv[2]; im = np.asarray(Image.open(img).convert('L')).astype(float)
ox, oy = map(float, sys.argv[3].split(',')); k = float(sys.argv[4]); out = sys.argv[5]
C = {c['id']: c for c in d['top_panel']['controls']}
pts = []
args = sys.argv[6:]
xyz = []
if '--xyz' in args:
    i = args.index('--xyz'); xyz = args[i + 1:]; args = args[:i]
for cid in args:
    c = C[cid]; px, py = ox + k * c['x'], oy + k * c['y']; hw, hd = 0.6 * k * c['w'], 0.6 * k * c['d']
    x0, x1, y0, y1 = int(px - hw), int(px + hw), int(py - hd), int(py + hd)
    win = im[y0:y1, x0:x1]; t = np.percentile(win, 60); m = win > max(t, 120)
    ys, xs = np.nonzero(m)
    cx, cy = x0 + xs.mean(), y0 + ys.mean()
    print(f'{cid:28s} map ({px:7.1f},{py:7.1f})  found ({cx:7.1f},{cy:7.1f})  shift ({cx - px:+5.1f},{cy - py:+5.1f})')
    pts.append({'id': cid, 'at': 'cap', 'px': [round(cx, 1), round(cy, 1)]})
for s in xyz:
    a, b = s.split('='); x, h, y = map(float, a.split(',')); u, v = map(float, b.split(','))
    pts.append({'xyz': [x, h, y], 'px': [u, v]})
w, h = Image.open(img).size
json.dump({'image': img, 'size': [w, h], 'points': pts}, open(out, 'w'), indent=1)
print('wrote', out, len(pts), 'points')
