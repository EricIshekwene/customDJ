"""List the drawing paths (in panel mm) whose bounding box lies inside a region, biggest first.

usage: python3 -I near.py <p11.json> <x0_mm> <y0_mm> <x1_mm> <y1_mm> [min_size_mm=1]
Frame as in vec_shapes.py (K = 1.458105 mm/pt, origin pt 312.84, 173.94). Callout-bubble contents are not removed here.
"""
import sys, json
K = 319.5 / (531.96 - 312.84); OX, OY = 312.84, 173.94
d = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2:6]); mn = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
rows = []
for p in d['paths']:
    a, b, c, e = (p['x0'] - OX) * K, (p['y0'] - OY) * K, (p['x1'] - OX) * K, (p['y1'] - OY) * K
    if a >= x0 and c <= x1 and b >= y0 and e <= y1 and max(c - a, e - b) >= mn:
        rows.append((max(c - a, e - b), a, b, c, e, p['types'][:14], 'F' if p['fill'] else '-', round(p['width'] or 0, 2)))
rows.sort(key=lambda r: -r[0])
for r in rows: print(f'{r[1]:7.2f} {r[2]:7.2f} {r[3]:7.2f} {r[4]:7.2f}  w {r[3]-r[1]:6.2f} d {r[4]-r[2]:6.2f}  c ({(r[1]+r[3])/2:7.2f},{(r[2]+r[4])/2:7.2f})  {r[5]:14s} {r[6]} {r[7]}')
