"""List concentric circle groups (dia >= min mm) in one view of the dimension drawing, in that view's mm.
usage: python3 -I circles.py <dim.json> <view top|front|rear|side_r> x0,y0,x1,y1 [min_dia_mm]
(for front/rear the second coordinate is z, for side_r the first is z)"""
import json, sys, collections
K = 25.4 / 72
d = json.load(open(sys.argv[1])); view = sys.argv[2]; x0, y0, x1, y1 = map(float, sys.argv[3].split(',')); mn = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
def tr(px, py):
    if view == 'top': return (px - 717.166) * K, (py - 1037.476) * K
    if view == 'front': return (px - 717.166) * K, (3004.72 - py) * K
    if view == 'rear': return (px - 717.166) * K, (py - 175.74) * K
    if view == 'side_r': return (3965.669 - px) * K, (py - 1037.476) * K
g = collections.defaultdict(list)
for p in d['paths']:
    w, h = p['w'] * K, p['h'] * K
    if w < mn or abs(w - h) > 0.04 * max(w, h) + 0.1 or 'c' not in p['types'] or p['types'].count('c') < 4: continue
    cx, cy = tr((p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2)
    if not (x0 <= cx <= x1 and y0 <= cy <= y1): continue
    g[(round(cx * 2) / 2, round(cy * 2) / 2)].append((round(cx, 2), round(cy, 2), round(w, 2), 'F' if p['fill'] else ''))
for k in sorted(g, key=lambda k: (k[1], k[0])):
    v = g[k]; print(f'{v[0][0]:7.2f} {v[0][1]:7.2f} ', ' '.join(f'{a[2]}{a[3]}' for a in sorted(v, key=lambda a: -a[2]))[:140])
