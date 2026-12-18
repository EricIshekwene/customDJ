"""Print every p5 path inside a deck-mm box: python3 -I p5_region.py x0 y0 x1 y1 [minsize_mm] [pts]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5_common import *
x0, y0, x1, y1 = map(float, sys.argv[1:5]); mn = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0; showpts = 'pts' in sys.argv
d = load(); out = []
for p in d['paths']:
    a, b = mm(p['x0'], p['y0']); c, e = mm(p['x1'], p['y1'])
    if a >= x0 and c <= x1 and b >= y0 and e <= y1 and max(c - a, e - b) >= mn:
        out.append((b, a, c, e, p))
for b, a, c, e, p in sorted(out, key=lambda t: (round(t[0]), t[1])):
    f = p['fill'] and round(p['fill'][0], 2); s = p['color'] and round(p['color'][0], 2)
    print(f'x {a:6.1f}-{c:6.1f}  y {b:6.1f}-{e:6.1f}  w {c - a:5.1f} d {e - b:5.1f}  {p["types"][:18]:18s} fill {f} stroke {s} lw {p["width"]}')
    if showpts: print('    ', [tuple(round(v, 1) for v in mm(*q)) for q in p['pts']][:40])
