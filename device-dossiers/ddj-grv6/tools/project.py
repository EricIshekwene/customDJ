"""Project panel points through a solved camera query (view=persp&fov=..&pos=..&look=..&up=..) to image px.
usage: python3 -I project.py <dossier.json> '<query>' W H x,height,y [x,height,y ...]   (panel mm; height above the desk)"""
import sys, json, math
import numpy as np
d = json.load(open(sys.argv[1])); q = dict(kv.split('=') for kv in sys.argv[2].split('&')); Wi, Hi = int(sys.argv[3]), int(sys.argv[4])
PW, PD = d['top_panel']['size_mm']
v = lambda s: np.array(list(map(float, s.split(','))))
pos, look, up = v(q['pos']), v(q['look']), v(q['up']); fov = float(q['fov'])
f = (Hi / 2) / math.tan(math.radians(fov) / 2)
zc = look - pos; zc /= np.linalg.norm(zc); xc = np.cross(zc, up); xc /= np.linalg.norm(xc); yc = np.cross(xc, zc)
out = []
for a in sys.argv[5:]:
    x, h, y = map(float, a.split(',')); P = np.array([x - PW / 2, h, y - PD / 2]) - pos
    cx, cy, cz = P @ xc, P @ yc, P @ zc
    out.append('%.1f,%.1f' % (Wi / 2 + f * cx / cz, Hi / 2 - f * cy / cz))
print(' '.join(out))
