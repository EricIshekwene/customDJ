"""List circle centres and diameters (mm) on the manual's top-panel page (ONE manual p5), clustered by centre.
usage: python3 -I circles.py <dump.json> [min_dia_mm]
Scale: k = 674 / (520.25 - 46.466) mm per pt, origin = rear-left body corner (46.466, 89.821) pt (ONE manual p5)."""
import sys, json
X0, Y0, K = 46.466, 89.821, 674.0 / (520.25 - 46.466)
d = json.load(open(sys.argv[1])); mind = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
cl = []
for p in d['paths']:
    if not (85 < p['y0'] and p['y1'] < 330 and 44 < p['x0'] and p['x1'] < 360): continue
    t = p['types']
    if not t or set(t) != {'c'} or abs(p['w'] - p['h']) > 0.15 or p['w'] * K < mind: continue
    f, s = p['fill'], p['color']
    if f is not None and s is not None and f[0] < 0.2 and s[0] == 1.0: continue  # callout bubbles
    cx, cy = ((p['x0'] + p['x1']) / 2 - X0) * K, ((p['y0'] + p['y1']) / 2 - Y0) * K; dia = p['w'] * K
    tag = ('F%.2f' % f[0]) if f is not None else 'S'
    for c in cl:
        if abs(c['x'] - cx) < 0.25 and abs(c['y'] - cy) < 0.25: c['d'].append((round(dia, 2), tag)); break
    else: cl.append({'x': cx, 'y': cy, 'd': [(round(dia, 2), tag)]})
for c in sorted(cl, key=lambda c: (round(c['y'] / 4), c['x'])):
    ds = sorted(set(c['d']), reverse=True)
    print('%7.2f %7.2f  n=%-3d %s' % (c['x'], c['y'], len(c['d']), ' '.join('%s%s' % (a, b) for a, b in ds[:10])))
