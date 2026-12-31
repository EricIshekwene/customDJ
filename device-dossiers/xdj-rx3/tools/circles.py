"""List circle-like paths on a dumped vector page, grouped by centre (pt). usage: circles.py <page.json> [min_pt]"""
import json, sys, collections
d = json.load(open(sys.argv[1])); mn = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
RED = (0.9009, 0.0, 0.0726)
out = []
for i, p in enumerate(d['paths']):
    if p['w'] < mn or abs(p['w'] - p['h']) > 0.03 * max(p['w'], p['h']) + 0.05: continue
    if 'c' not in p['types']: continue
    col = p['color']
    if col and abs(col[0] - 0.9009) < 0.01 and col[1] < 0.01: continue
    cx, cy = (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2
    out.append((round(cx, 2), round(cy, 2), round(p['w'], 3), p['types'][:12], 'F' if p['fill'] else 'S', i))
groups = collections.defaultdict(list)
for o in out: groups[(round(o[0] * 2) / 2, round(o[1] * 2) / 2)].append(o)
for k in sorted(groups, key=lambda k: (k[1], k[0])):
    g = groups[k]; print(k, ' '.join(f"{o[2]}{o[4]}" for o in sorted(g, key=lambda o: -o[2])))
