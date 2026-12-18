import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from qs3_common import *
P = load(); out = []
ymin = float(sys.argv[1]) if len(sys.argv) > 1 else -99; ymax = float(sys.argv[2]) if len(sys.argv) > 2 else 999
for p in P:
    x0, y0, x1, y1 = box_mm(p); w, h = x1 - x0, y1 - y0
    if max(w, h) < 2.5: continue
    if not (ymin <= (y0 + y1) / 2 <= ymax): continue
    t = p['types']
    if 'c' in t and abs(w - h) / max(w, h) < 0.03 and t.count('c') >= 4: continue   # circles listed elsewhere
    out.append((round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2), round(w, 2), round(h, 2), t[:16], len(t), [round(v, 2) for v in (p['fill'] or [])], [round(v, 2) for v in (p['color'] or [])], p['width']))
out.sort(key=lambda r: (round(r[1] / 3), r[0]))
for r in out: print(*r)
print(len(out))
