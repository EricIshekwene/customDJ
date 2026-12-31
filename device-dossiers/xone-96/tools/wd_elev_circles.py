"""Circles (closed curves, w ~ h) in an elevation view of the W&D drawing, grouped by centre, in (u, z) mm.
usage: python3 -I tools/wd_elev_circles.py <front|rear|side> > work/circles-<view>.txt"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
view = sys.argv[1]; cfg = json.load(open(os.path.join(ROOT, 'work', 'views.json')))[view]
box = {'front': (180, 600, 440, 700), 'rear': (180, 60, 440, 180), 'side': (590, 590, 890, 700)}[view]
d = load(); circ = []
for p in d['paths']:
    if not (box[0] <= p['x0'] and p['x1'] <= box[2] and box[1] <= p['y0'] and p['y1'] <= box[3]): continue
    t = p['types']
    if t.count('c') >= 4 and abs(p['w'] - p['h']) < 0.15 and p['w'] > 0.5 and set(t) <= {'c'}:
        cx, cy = (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2
        u = (cx - cfg['ox']) * cfg['su'] * K; z = (cy - cfg['oz']) * cfg['sz'] * K
        circ.append((u, z, round(p['w'] * K, 2)))
groups = []
for c in circ:
    for g in groups:
        if abs(g[0] - c[0]) < 0.5 and abs(g[1] - c[1]) < 0.5: g[2].add(c[2]); break
    else: groups.append([c[0], c[1], {c[2]}])
groups.sort(key=lambda g: (round(-g[1] / 3), g[0]))
for g in groups: print(f"{g[0]:7.2f} {g[1]:7.2f}  " + ' '.join(str(v) for v in sorted(g[2], reverse=True)))
