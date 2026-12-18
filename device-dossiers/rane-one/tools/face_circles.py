"""List circles and small rectangles on a face drawing of the ONE manual (p8 front, p9 rear), in mm.
usage: python3 -I face_circles.py <dump.json> <x_left_pt> <x_right_pt> <y_bottom_pt> <z_bottom_mm> [width_mm=674] [min_mm=1.5]
x is measured from the drawing's left edge (front: unit x; rear: x_rear_view), z up from the desk (y_bottom_pt = z_bottom_mm).
Circles are clustered by centre; rectangles are 're' items or closed 4-line outlines."""
import sys, json
d = json.load(open(sys.argv[1])); xl, xr, yb, zb = map(float, sys.argv[2:6])
W = float(sys.argv[6]) if len(sys.argv) > 6 else 674.0; mn = float(sys.argv[7]) if len(sys.argv) > 7 else 1.5
K = W / (xr - xl)
print('k = %.5f mm/pt' % K)
cl = []
for p in d['paths']:
    t = p['types']
    if p['y1'] > yb + 1 or p['y0'] < yb - 60: continue
    f, s = p['fill'], p['color']
    if f is not None and s is not None and f[0] < 0.2 and s[0] == 1.0: continue
    if t and set(t) == {'c'} and abs(p['w'] - p['h']) < 0.15 and p['w'] * K >= mn:
        cx, cz = ((p['x0'] + p['x1']) / 2 - xl) * K, zb + (yb - (p['y0'] + p['y1']) / 2) * K
        for c in cl:
            if abs(c['x'] - cx) < 0.3 and abs(c['z'] - cz) < 0.3: c['d'].append(round(p['w'] * K, 2)); break
        else: cl.append({'x': cx, 'z': cz, 'd': [round(p['w'] * K, 2)]})
for c in sorted(cl, key=lambda c: c['x']):
    print('circle x %7.2f z %6.2f  dia %s' % (c['x'], c['z'], sorted(set(c['d']), reverse=True)[:6]))
