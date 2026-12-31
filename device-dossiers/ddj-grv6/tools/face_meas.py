"""Read the rear (manual p.51) and front (p.53) vector elevations in mm.
usage: python3 -I face_meas.py <pN.json> rear|front circles|shapes|glyphs [minsize]
u = mm from the viewer's left edge of the body outline, z = mm above the desk (bottom of the feet).
Scale: drawn body width = published 711.4 mm (rear 412.374 pt, front 410.277 pt)."""
import json, sys
D = json.load(open(sys.argv[1])); face = sys.argv[2]; mode = sys.argv[3]; minsz = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
X0, X1, YB = (52.683, 465.057, 144.117) if face == 'rear' else (52.801, 463.078, 144.145)
S = 711.4 / (X1 - X0)
P = [r for r in D['paths'] if r['y0'] > 95 and r['y1'] < 150 and r['x0'] > 45 and r['x1'] < 470 and not (r['color'] and r['color'][0] > 0.8 and r['color'][1] < 0.3)]
col = lambda c: '-' if c is None else '%.2f' % c[0]
def mm(r): return ((r['x0'] + r['x1']) / 2 - X0) * S, (YB - (r['y0'] + r['y1']) / 2) * S, r['w'] * S, r['h'] * S
seen = set()
for r in sorted(P, key=lambda r: (r['x0'])):
    u, z, w, h = mm(r)
    circ = r['types'].startswith('cccc') and abs(r['w'] - r['h']) < 0.15
    if mode == 'circles' and not circ: continue
    if mode == 'shapes' and circ: continue
    if max(w, h) < minsz: continue
    if mode == 'glyphs' and not (r['fill'] is not None and r['color'] is None and w < 4.5 and h < 3.7): continue
    k = (round(u, 1), round(z, 1), round(w, 1), round(h, 1))
    if k in seen: continue
    seen.add(k); print('u %7.2f z %6.2f  w %6.2f h %6.2f  %-12s F%s S%s' % (u, z, w, h, r['types'][:12], col(r['fill']), col(r['color'])))
