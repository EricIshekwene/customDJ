"""List vector paths of the manual top view (p9) in deck mm. usage: python3 -I tools/p9_list.py work/p9.json [minsize_mm] [x0 y0 x1 y1 mm window]"""
import json, sys, math
K = 458 / 467.532; OX, OY = 56.787, 29.547
def mm(x, y): return ((x - OX) * K, (y - OY) * K)
d = json.load(open(sys.argv[1])); mins = float(sys.argv[2]) if len(sys.argv) > 2 else 2
win = list(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else None
SP = mm((92.515 + 431.425) / 2, (39.245 + 378.155) / 2)
out = []
for p in d['paths']:
    if p['y1'] > 392: continue
    x0, y0 = mm(p['x0'], p['y0']); x1, y1 = mm(p['x1'], p['y1']); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = x1 - x0, y1 - y0
    if max(w, h) < mins: continue
    r = math.hypot(cx - SP[0], cy - SP[1])
    if 149 < r < 167 and max(w, h) < 4: continue  # strobe dots
    if win and not (win[0] <= cx <= win[2] and win[1] <= cy <= win[3]): continue
    f = 'F%.2f' % p['fill'][0] if p['fill'] else ''
    out.append((cy, cx, f'{cx:7.2f} {cy:7.2f}  w{w:6.2f} d{h:6.2f}  {p["types"][:20]:20s} {f} lw{p["width"]}'))
for o in sorted(out): print(o[2])
print('spindle', SP)
