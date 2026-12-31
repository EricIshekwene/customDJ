"""Cluster circle-like paths by centre. usage: python3 -I tools/circ.py work/p5.json [x0 y0 x1 y1] [mindia]"""
import json, sys
d = json.load(open(sys.argv[1])); P = d['paths']
box = list(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else [-1e9, -1e9, 1e9, 1e9]
mind = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
cl = []
for i, p in enumerate(P):
    if not (p['x0'] >= box[0] and p['y0'] >= box[1] and p['x1'] <= box[2] and p['y1'] <= box[3]): continue
    if 'c' not in p['types'] or p['w'] < mind or abs(p['w'] - p['h']) > 0.12 * p['w']: continue
    cx, cy = (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2
    for c in cl:
        if abs(c['x'] - cx) < 1.5 and abs(c['y'] - cy) < 1.5: c['d'].append((round(p['w'], 2), 'F' if p['fill'] else 'S')); break
    else: cl.append({'x': cx, 'y': cy, 'd': [(round(p['w'], 2), 'F' if p['fill'] else 'S')]})
cl.sort(key=lambda c: (round(c['y'] / 5), c['x']))
for c in cl: print(f"{c['x']:7.2f} {c['y']:7.2f}", sorted(set(c['d']), reverse=True)[:10])
