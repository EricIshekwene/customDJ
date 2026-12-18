"""List circle-like paths (closed curves, w ~ h) in the top view, grouped by centre, in mm.
usage: python3 -I tools/wd_circles.py > work/circles.txt"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
d = load(); P = top_paths(d)
circ = []
for p in P:
    t = p['types']
    if t.count('c') >= 4 and abs(p['w'] - p['h']) < 0.15 and p['w'] > 0.5 and set(t) <= {'c'}:
        cx, cy = (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2
        circ.append((cx, cy, p['w'], p['fill'] is not None, p['width']))
# group by centre
groups = []
for c in sorted(circ, key=lambda c: (round(c[1], 0), c[0])):
    for g in groups:
        if abs(g['cx'] - c[0]) < 0.4 and abs(g['cy'] - c[1]) < 0.4: g['d'].add((round(c[2] * K, 2), c[3])); break
    else: groups.append({'cx': c[0], 'cy': c[1], 'd': {(round(c[2] * K, 2), c[3])}})
out = []
for g in groups:
    x, y = mm(g['cx'], g['cy']); ds = sorted(g['d'], key=lambda v: -v[0])
    out.append({'x': round(x, 2), 'y': round(y, 2), 'dias': ds})
out.sort(key=lambda o: (o['y'], o['x']))
json.dump(out, open(os.path.join(ROOT, 'work', 'circles.json'), 'w'))
for o in out: print(f"{o['x']:7.2f} {o['y']:7.2f}  " + ' '.join(f"{v}{'F' if f else ''}" for v, f in o['dias']))
print(len(out), 'groups', file=sys.stderr)
