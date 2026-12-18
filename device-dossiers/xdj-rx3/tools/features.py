"""Extract closed shapes (circles, rounded rects, fills) from the dumped top drawing (manual rev C p.19) in panel mm.
usage: python3 -I features.py work/p19.json work/features.json
Scale: body width 376.135 pt = published 728.1 mm (1.935741 mm/pt); origin = rear-left corner of the main top face
(71.393, 229.187 pt). Red callout boxes and their white halos are dropped."""
import json, sys
K = 728.1 / 376.135; X0, Y0 = 71.393, 229.187
d = json.load(open(sys.argv[1])); out = []
def isred(c): return c and abs(c[0] - 0.9009) < 0.02 and c[1] < 0.02
def iswhite(c): return c and min(c) > 0.99
for i, p in enumerate(d['paths']):
    if isred(p['color']) or (iswhite(p['color']) and not p['fill']): continue
    w, h = p['w'] * K, p['h'] * K
    if w < 1.0 and h < 1.0: continue
    t = p['types']; closed = p['closed'] or (p['pts'] and p['pts'][0] == p['pts'][-1])
    circ = ('c' in t and abs(w - h) < 0.04 * max(w, h) + 0.1 and t.count('c') >= 4 and t.count('l') <= 4)
    kind = 'circle' if circ else ('rect' if (closed or t.endswith('l')) and 'l' in t else 'path')
    fill = p['fill']; fk = None
    if fill: fk = 'dark' if max(fill) < 0.3 else ('light' if min(fill) > 0.85 else 'mid')
    out.append({'i': i, 'kind': kind, 'x': round((p['x0'] + p['x1']) / 2 * K - X0 * K, 2), 'y': round((p['y0'] + p['y1']) / 2 * K - Y0 * K, 2),
                'w': round(w, 2), 'd': round(h, 2), 'fill': fk, 'stroke': bool(p['color']), 'lw': p['width'], 'types': t[:24], 'n': len(t)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'features ->', sys.argv[2])
