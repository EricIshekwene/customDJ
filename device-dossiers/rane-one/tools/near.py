"""List the vector paths inside a box on the ONE manual p5, in mm (top-panel frame).
usage: python3 -I near.py <dump.json> x0 y0 x1 y1 [minsize_mm]"""
import sys, json
X0, Y0, K = 46.466, 89.821, 674.0 / (520.25 - 46.466)
d = json.load(open(sys.argv[1])); a, b, c, e = map(float, sys.argv[2:6]); ms = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
seen = set()
for p in d['paths']:
    x0, y0, x1, y1 = (p['x0'] - X0) * K, (p['y0'] - Y0) * K, (p['x1'] - X0) * K, (p['y1'] - Y0) * K
    if x0 < a or x1 > c or y0 < b or y1 > e or max(x1 - x0, y1 - y0) < ms: continue
    f = p['fill']; s = p['color']
    if f is not None and s is not None and f[0] < 0.2 and s[0] == 1.0: continue
    key = (round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2), p['types'][:12])
    if key in seen: continue
    seen.add(key)
    print('%7.2f %7.2f %7.2f %7.2f  w%6.2f d%6.2f  c(%6.2f,%6.2f) %-14s %s' % (x0, y0, x1, y1, x1 - x0, y1 - y0, (x0 + x1) / 2, (y0 + y1) / 2, p['types'][:14], ('F%.2f' % f[0]) if f else ('S%.2f' % (p['width'] or 0))))
