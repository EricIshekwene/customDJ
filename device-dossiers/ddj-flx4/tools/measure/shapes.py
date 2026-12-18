"""List the shapes on the manual's top-panel page (p.11) in panel mm.
usage: python3 -I shapes.py <p11.json from pdf_vectors.py dump> [filter]
Scale: the body outline (outer edge of the drawn stroke) is 384.515 pt wide = published 482 mm."""
import sys, json, math
d = json.load(open(sys.argv[1])); P = d['paths']
X0, X1, Y0, Y1 = 65.939, 450.454, 120.72, 333.959
K = 482.0 / (X1 - X0)
def mm(x, y): return round((x - X0) * K, 2), round((y - Y0) * K, 2)
RED = [0.9333180785179138, 0.18037690222263336, 0.16470588743686676]
out = []
for i, p in enumerate(P):
    if p['fill'] == RED or p['w'] * p['h'] > 20000: continue
    cx, cy = mm((p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2)
    w, h = round(p['w'] * K, 2), round(p['h'] * K, 2)
    fill = 'D' if p['fill'] and p['fill'][0] < 0.3 else ('L' if p['fill'] and p['fill'][0] < 0.95 else ('W' if p['fill'] else '-'))
    nc = p['types'].count('c'); nl = p['types'].count('l')
    kind = 'circ' if abs(w - h) < 0.25 and nc >= 4 and nl <= 2 and w > 1.5 else ('rrect' if nc in (4, 8) and nl >= 4 else '')
    out.append(dict(i=i, cx=cx, cy=cy, w=w, h=h, fill=fill, kind=kind, types=p['types'][:40], n=len(p['types'])))
json.dump({'k_mm_per_pt': K, 'shapes': out}, open(sys.argv[1].replace('.json', '_mm.json'), 'w'))
flt = sys.argv[2] if len(sys.argv) > 2 else None
for s in out:
    if flt and s['kind'] != flt: continue
    print(f"{s['i']:5d} {s['kind']:6s} {s['fill']} c=({s['cx']:7.2f},{s['cy']:7.2f}) {s['w']:7.2f} x {s['h']:7.2f}  n={s['n']} {s['types'][:24]}")
print('K =', K)
