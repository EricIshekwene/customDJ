"""Project dossier control points through a solved camera.  usage: python3 -I tools/project_pts.py <dossier> <solved.json> id[@h] ...
(@h overrides the height above the top face; default: the control's h)"""
import json, math, sys
import numpy as np
d = json.load(open(sys.argv[1])); cam = json.load(open(sys.argv[2])); C = {c['id']: c for c in d['top_panel']['controls']}
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos, look, up = (np.array(list(map(float, q[k].split(',')))) for k in ('pos', 'look', 'up'))
w, h = cam['size']; f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
for a in sys.argv[3:]:
    i, _, hh = a.partition('@'); c = C[i]; hh = float(hh) if hh else (c.get('h') or 0)
    p = np.array([c['x'] - W / 2, TOP + hh, c['y'] - D / 2]) - pos; zc = p @ fwd
    print(i, hh, '%.1f,%.1f' % (w / 2 + f * (p @ r) / zc, h / 2 - f * (p @ u) / zc))
