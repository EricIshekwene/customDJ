"""List vector paths of the manual's top-panel drawing (p.6) in panel mm, outside the platter ring.
usage: python3 -I p6_list.py work/p6.json [xmin ymin xmax ymax (mm)]"""
import json, sys, math
d = json.load(open(sys.argv[1]))
# body outline (outer edge lines) in pt
X0, X1, Y0, Y1 = 204.093, 361.133, 200.213, 375.214
K = 368.0 / (X1 - X0)  # mm per pt, scaled by the published width
box = list(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else None
CX, CY = (210.469 + 354.773) / 2, (225.377 + 369.618) / 2
for p in d['paths']:
    x0, y0, x1, y1 = (p['x0'] - X0) * K, (p['y0'] - Y0) * K, (p['x1'] - X0) * K, (p['y1'] - Y0) * K
    if x1 < 0 or x0 > 370 or y1 < 0 or y0 > 415: continue
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if box and not (box[0] <= cx <= box[2] and box[1] <= cy <= box[3]): continue
    col = p['fill'] or p['color']; col = '#%02x%02x%02x' % tuple(int(v * 255) for v in col) if col else None
    print(f"{cx:7.2f} {cy:7.2f}  w {x1-x0:6.2f} d {y1-y0:6.2f}  {p['types'][:14]:14s} {'F' if p['fill'] else 'S'} {col} {p['width']}")
