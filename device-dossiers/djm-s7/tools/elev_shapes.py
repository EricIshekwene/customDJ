"""List shapes on the front (p.10) or rear (p.11) elevation in mm: x from the viewer's left, z up from the desk.
usage: python3 -I tools/elev_shapes.py <10|11> [min_mm=2]   (adapted from djm-s11/tools/elev_shapes.py)"""
import sys, os, json
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pg = int(sys.argv[1]); mins = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
v = json.load(open(os.path.join(DEV, 'work', 'v%d.json' % pg))); o = v['paths'][3]
k = 267.0 / o['w']; ox, ob = o['x0'], o['y1']
def col(c): return None if c is None else '#%02x%02x%02x' % tuple(int(round(t * 255)) for t in c)
rows = []
for p in v['paths']:
    c = p.get('color')
    if c and c[0] > 0.85 and c[1] < 0.2: continue
    if c == [1.0, 1.0, 1.0] and (p.get('width') or 0) >= 1.9: continue
    if p['x0'] < ox - 1 or p['x1'] > ox + o['w'] + 1 or p['y0'] < o['y0'] - 1 or p['y1'] > ob + 1: continue
    w, h = p['w'] * k, p['h'] * k
    if max(w, h) < mins: continue
    x = ((p['x0'] + p['x1']) / 2 - ox) * k; z = (ob - (p['y0'] + p['y1']) / 2) * k
    rows.append((round(z, 2), round(x, 2), round(w, 2), round(h, 2), p['types'][:16], col(p.get('fill')), col(c), p['i'], round((ob - p['y0']) * k, 2), round((ob - p['y1']) * k, 2)))
for r in sorted(rows, key=lambda r: (r[1], r[0])): print('x %7.2f z %6.2f  %6.2f x %6.2f  z %6.2f..%6.2f %s fill=%s col=%s #%d' % (r[1], r[0], r[2], r[3], r[9], r[8], r[4], r[5], r[6], r[7]))
