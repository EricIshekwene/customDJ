"""Silhouettes standing above the top plate in the front or rear elevation (manual p.15), in unit mm.
The elevations are drawn at the top drawing's scale (0.62041 mm/pt; part sizes agree), centred on the unit centre.
usage: python3 -I tools/elevtop.py <front|rear> [zmin=86.5]"""
import sys, json, os
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
which = sys.argv[1]; zmin = float(sys.argv[2]) if len(sys.argv) > 2 else 86.5
K = 290.0 / 467.433; XM = (61.671 + 519.432) / 2
BASE, YR = (239.56, (55, 240)) if which == 'front' else (451.03, (280, 452))
d = json.load(open(os.path.join(DEV, 'work/v15.json')))
pts = []
for p in d['paths']:
    if not (YR[0] <= p['y0'] and p['y1'] <= YR[1]): continue
    zt = (BASE - p['y0']) * K
    if zt < zmin: continue
    xs = [(q[0] - XM) * K + 145 for q in p['pts']]; zs = [(BASE - q[1]) * K for q in p['pts']]
    xs = [x for x, z in zip(xs, zs) if z >= zmin] or xs
    x0, x1 = min(xs), max(xs)
    if which == 'rear': x0, x1 = 290 - x1, 290 - x0   # rear view is mirrored: report unit x
    pts.append((x0, x1, zt))
pts.sort(); cl = []
for q in pts:
    if cl and q[0] < cl[-1][1] + 0.4: cl[-1] = [min(cl[-1][0], q[0]), max(cl[-1][1], q[1]), max(cl[-1][2], q[2])]
    else: cl.append(list(q))
for c in cl:
    if c[1] - c[0] > 0.8: print('unit x %7.2f..%7.2f  c %7.2f  w %6.2f  top z %6.2f  (h above plate %.2f)' % (c[0], c[1], (c[0] + c[1]) / 2, c[1] - c[0], c[2], c[2] - 86.40))
