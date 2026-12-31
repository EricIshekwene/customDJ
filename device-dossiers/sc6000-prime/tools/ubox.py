"""Union bounding box (panel mm) of the unfilled drawing paths inside a region, plus distinct path extents.

usage: python3 -I ubox.py <p11.json> <x0> <y0> <x1> <y1>   (frame as in vec_shapes.py)"""
import sys, json
K = 319.5 / (531.96 - 312.84); OX, OY = 312.84, 173.94
d = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2:6])
B = []
for p in d['paths']:
    a, b, c, e = (p['x0'] - OX) * K, (p['y0'] - OY) * K, (p['x1'] - OX) * K, (p['y1'] - OY) * K
    if a >= x0 and c <= x1 and b >= y0 and e <= y1 and not p['fill']: B.append((a, b, c, e))
if B:
    a, b, c, e = min(q[0] for q in B), min(q[1] for q in B), max(q[2] for q in B), max(q[3] for q in B)
    print(f'union x {a:.2f}..{c:.2f} y {b:.2f}..{e:.2f}  w {c-a:.2f} d {e-b:.2f} centre ({(a+c)/2:.2f}, {(b+e)/2:.2f})  n={len(B)}')
