import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from qs3_common import *
P = load(); out = []
for p in P:
    if 'c' in p['types'] and p['w'] > 0.8 and abs(p['w'] - p['h']) / max(p['w'], p['h']) < 0.03 and p['types'].count('c') >= 4:
        x0, y0, x1, y1 = box_mm(p); out.append((round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2), round(x1 - x0, 2), p['types'][:14], [round(v, 2) for v in (p['fill'] or [])], [round(v, 2) for v in (p['color'] or [])]))
out.sort(key=lambda r: (round(r[1] / 4), r[0]))
for r in out: print(*r)
print(len(out))
