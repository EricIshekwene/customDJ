"""Back-project image px on the Silver top render to top-face mm at a given height (solved camera work/cams/solved_top.json).
usage: python3 -I tools/bp.py <dossier.json> px,py,h [px,py,h ...]"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(sys.argv[1])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
cam = json.load(open(os.path.join(ROOT, 'work/cams/solved_top.json'))); q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos, look, up = (np.array(list(map(float, q[k].split(',')))) for k in ('pos', 'look', 'up'))
w, h = cam['size']; f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
for a in sys.argv[2:]:
    px, py, hh = map(float, a.split(','))
    ray = fwd + r * (px - w / 2) / f - u * (py - h / 2) / f; t = (TOP + hh - pos[1]) / ray[1]; p = pos + ray * t
    print(f"{a:28s} -> x {p[0] + W / 2:7.2f}  y {p[2] + D / 2:7.2f}")
