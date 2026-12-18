"""Extract closed shapes (circles, rects, fills) from the dumped dimension drawing (XDJ-AZ_dimensions_drawing_addendum.pdf p.1)
in panel mm, for the top view only.
usage: python3 -I features.py <dim.json> <features.json>
Scale: the drawing is 1:1 (the 895 mm dimension spans 2537.007 pt = 895.00 mm at 25.4/72 mm per pt).
Origin = rear-left corner of the top face: x0 = 717.166 pt (left end of the 895 dimension), y0 = 1037.476 pt
(rear end of the 443 dimension)."""
import json, sys
K = 25.4 / 72; X0, Y0 = 717.166, 1037.476
d = json.load(open(sys.argv[1])); out = []
for i, p in enumerate(d['paths']):
    if not (690 < p['x0'] and p['x1'] < 3280 and 850 < p['y0'] and p['y1'] < 2300): continue
    w, h = p['w'] * K, p['h'] * K
    if w < 0.5 and h < 0.5: continue
    t = p['types']; closed = p['closed'] or (p['pts'] and p['pts'][0] == p['pts'][-1])
    circ = ('c' in t and abs(w - h) < 0.04 * max(w, h) + 0.1 and t.count('c') >= 4 and t.count('l') <= 4)
    kind = 'circle' if circ else ('rect' if t == 're' or ((closed or t.endswith('l')) and 'l' in t) else 'path')
    fill = p['fill']; fk = None
    if fill: fk = 'dark' if max(fill) < 0.3 else ('light' if min(fill) > 0.85 else 'mid')
    out.append({'i': i, 'kind': kind, 'x': round(((p['x0'] + p['x1']) / 2 - X0) * K, 2), 'y': round(((p['y0'] + p['y1']) / 2 - Y0) * K, 2),
                'w': round(w, 2), 'd': round(h, 2), 'x0': round((p['x0'] - X0) * K, 2), 'y0': round((p['y0'] - Y0) * K, 2),
                'x1': round((p['x1'] - X0) * K, 2), 'y1': round((p['y1'] - Y0) * K, 2),
                'fill': fk, 'stroke': bool(p['color']), 'lw': p['width'], 'types': t[:24], 'n': len(t)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'features ->', sys.argv[2])
