"""Extract shapes (circles, rects, other paths) from the dumped top drawing (operating instructions DRI1625B p.29) in panel mm.
usage: python3 -I tools/features.py work/p29.json work/features.json
Scale: the drawn outline is 326.558 pt wide = published width 878.0 mm (K = 2.688649 mm per pt). Its depth comes out at
466.09 mm (published 466.1). Origin = rear-left corner of the MAIN top face: x0 = 93.764 pt, the main rear edge lies
23.08 mm in front of the screen-housing rear edge (y0 = 129.286 pt + 23.08 mm). Red callout boxes are dropped."""
import json, sys
K = 878.0 / 326.558; X0 = 93.764; YH = 129.286; HOUSING = 23.08
def mx(x): return (x - X0) * K
def my(y): return (y - YH) * K - HOUSING
d = json.load(open(sys.argv[1])); out = []
def isred(c): return c and c[0] > 0.9 and c[1] < 0.1 and c[2] < 0.1
for i, p in enumerate(d['paths']):
    if isred(p['color']) or (p['fill'] and isred(p['fill'])): continue
    if p['x1'] < 93 or p['x0'] > 421 or p['y1'] < 128 or p['y0'] > 304: continue
    w, h = p['w'] * K, p['h'] * K
    if w < 0.4 and h < 0.4: continue
    t = p['types']
    circ = ('c' in t and abs(w - h) < 0.04 * max(w, h) + 0.1 and t.count('c') >= 4 and t.count('l') <= 4)
    kind = 'circle' if circ else ('rect' if 'l' in t or t == 're' else 'path')
    fill = p['fill']; fk = None
    if fill: fk = 'dark' if max(fill) < 0.3 else ('light' if min(fill) > 0.95 else 'mid')
    out.append({'i': i, 'kind': kind, 'x': round(mx((p['x0'] + p['x1']) / 2), 2), 'y': round(my((p['y0'] + p['y1']) / 2), 2),
                'w': round(w, 2), 'd': round(h, 2), 'x0': round(mx(p['x0']), 2), 'y0': round(my(p['y0']), 2), 'x1': round(mx(p['x1']), 2), 'y1': round(my(p['y1']), 2),
                'fill': fk, 'stroke': bool(p['color']), 'lw': p['width'] and round(p['width'] * K, 3), 'types': t[:24], 'n': len(t)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'features ->', sys.argv[2])
