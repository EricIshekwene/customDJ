"""Image px of the top-face corners (rear-left, rear-right, front-right, front-left) through a solved camera.
usage: python3 -I tools/cam_corners.py <dossier.json> <solved.json> [image_width]"""
import json, math, sys
import numpy as np
d = json.load(open(sys.argv[1])); cam = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos, look, up = (np.array(list(map(float, q[k].split(',')))) for k in ('pos', 'look', 'up'))
w, h = cam['size']; sx = (float(sys.argv[3]) / w) if len(sys.argv) > 3 else 1.0; f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
def P(x, y, hh=0.0):
    p = np.array([x - W / 2, TOP + hh, y - D / 2]) - pos; zc = p @ fwd
    return ((w / 2 + f * (p @ r) / zc) * sx, (h / 2 - f * (p @ u) / zc) * sx)
print(' '.join('%.1f,%.1f' % P(x, y) for x, y in [(0, 0), (W, 0), (W, D), (0, D)]))
