"""Query the manual page-13 front / rear elevations in mm (x from the unit's left edge for the front, from the viewer's
left for the rear view; z up from the desk).  Front: body x 65.301..446.316 pt, desk y 172.366 pt, 732 mm / 381.015 pt = 1.92119 mm/pt;
check: outline height 42.889 pt = 82.40 mm (published 82.4 mm). Rear: body x 65.301..455.647 pt, desk y 469.589 pt,
732 mm / 390.346 pt = 1.87526 mm/pt; check: outline height 43.940 pt = 82.40 mm.
usage: python3 -I q13.py <m13.json> front|rear x0 z0 x1 z1 [minsize]"""
import sys, json
a = sys.argv[1:]; d = json.load(open(a[0])); face = a[1]; xa, za, xb, zb = map(float, a[2:6]); mins = float(a[6]) if len(a) > 6 else 1.0
X0 = 65.301
if face == 'front': S = 732 / 381.015; YB = 172.366
else: S = 732 / 390.346; YB = 469.589   # the rear view is drawn at its own scale: 390.346 pt wide, 43.94 pt (82.40 mm) high
g = lambda v: 'none' if v is None else '%.2f' % (sum(v) / 3); seen = set()
for p in sorted(d['paths'], key=lambda p: (p['x0'], p['y0'])):
    c = p['color']; f = p['fill']
    if (c and c[0] > 0.85 and c[1] < 0.2) or (f and f[0] > 0.85 and f[1] < 0.2) or (c and min(c) > 0.99 and (p['width'] or 0) > 1.5): continue
    x0 = (p['x0'] - X0) * S; x1 = (p['x1'] - X0) * S; z1 = (YB - p['y0']) * S; z0 = (YB - p['y1']) * S
    if x0 >= xa and x1 <= xb and z0 >= za and z1 <= zb and (x1 - x0 >= mins or z1 - z0 >= mins):
        k = (round(x0, 1), round(z0, 1), round(x1 - x0, 1), round(z1 - z0, 1))
        if k in seen: continue
        seen.add(k); print('c %7.2f %6.2f  wh %6.2f %6.2f  box %7.2f %6.2f %7.2f %6.2f %-14s F%s S%s' % ((x0 + x1) / 2, (z0 + z1) / 2, x1 - x0, z1 - z0, x0, z0, x1, z1, p['types'][:14], g(f), g(c)))
