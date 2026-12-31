"""Sample the median colour of the Silver top render at top-face mm points (through the solved camera).
usage: python3 -I tools/sample_mm.py <dossier.json> name:x,y [name:x,y ...]"""
import json, os, sys, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(sys.argv[1])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
cam = json.load(open(os.path.join(ROOT, 'work/cams/solved_top.json'))); q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos, look, up = (np.array(list(map(float, q[k].split(',')))) for k in ('pos', 'look', 'up'))
w, h = cam['size']; f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
a = np.asarray(Image.open(os.path.join(ROOT, 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg')).convert('RGB')).astype(float)
for s in sys.argv[2:]:
    n, xy = s.split(':'); x, y = map(float, xy.split(','))
    p = np.array([x - W / 2, TOP, y - D / 2]) - pos; zc = p @ fwd; px, py = int(w / 2 + f * (p @ r) / zc), int(h / 2 - f * (p @ u) / zc)
    pt = a[py - 5:py + 5, px - 5:px + 5].reshape(-1, 3); m = np.median(pt, 0)
    print(f"{n:16s} mm ({x},{y}) px ({px},{py}) #{int(m[0]):02x}{int(m[1]):02x}{int(m[2]):02x} std {pt.std(0).mean():.1f}")
