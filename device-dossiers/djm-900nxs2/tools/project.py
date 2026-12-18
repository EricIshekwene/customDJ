"""Project dossier points (x, height, y in mm) into an image with a solved viewer query (three.js camera conventions).
usage: python3 -I project.py <dossier.json> <w> <h> '<query>' x,h,y [x,h,y ...]"""
import sys, json, math
import numpy as np
from urllib.parse import parse_qs
d = json.load(open(sys.argv[1])); W, D = d['top_panel']['size_mm']; w, h = float(sys.argv[2]), float(sys.argv[3])
q = {k: v[0] for k, v in parse_qs(sys.argv[4]).items()}; V = lambda k: np.array(list(map(float, q[k].split(','))))
pos, look, up = V('pos'), V('look'), V('up') if 'up' in q else np.array([0, 1.0, 0]); f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
z = pos - look; z /= np.linalg.norm(z); x = np.cross(up, z); x /= np.linalg.norm(x); y = np.cross(z, x)
for s in sys.argv[5:]:
    px, ph, py = map(float, s.split(',')); p = np.array([px - W / 2, ph, py - D / 2]) - pos; c = np.array([p @ x, p @ y, p @ z])
    print(s, '->', round(w / 2 + f * c[0] / -c[2], 1), round(h / 2 - f * c[1] / -c[2], 1))
