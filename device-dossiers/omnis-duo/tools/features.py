"""Extract shapes (circles, rects, fills) from the dumped manual cover drawing (DRI1882B p.1) in panel mm.
usage: python3 -I tools/features.py work/p1.json work/features.json
Scale: outer top outline 419.545 pt = published 500 mm wide (1.191767 mm/pt); its depth 257.602 pt then = 307.0 mm
(published 307). Origin = rear-left corner of the outer top outline (48.167, 128.287 pt)."""
import json, sys
K = 500 / 419.545; X0, Y0 = 48.167, 128.287
d = json.load(open(sys.argv[1])); out = []
for i, p in enumerate(d['paths']):
    w, h = p['w'] * K, p['h'] * K
    if p['w'] > 500 or (w < 0.4 and h < 0.4): continue
    col = p['color']
    if col and col[0] > 0.8 and col[1] < 0.3: continue          # red callouts (p.25)
    if col and min(col) > 0.99 and not p['fill']: continue        # white halos
    t = p['types']
    circ = ('c' in t and abs(w - h) < 0.04 * max(w, h) + 0.1 and t.count('c') >= 4 and t.count('l') <= 4)
    kind = 'circle' if circ else ('rect' if 'l' in t or 're' in t else 'path')
    fill = p['fill']; fk = None
    if fill: fk = 'dark' if max(fill) < 0.3 else ('light' if min(fill) > 0.85 else 'mid')
    out.append({'i': i, 'kind': kind, 'x': round(((p['x0'] + p['x1']) / 2 - X0) * K, 2), 'y': round(((p['y0'] + p['y1']) / 2 - Y0) * K, 2),
                'w': round(w, 2), 'd': round(h, 2), 'x0': round((p['x0'] - X0) * K, 2), 'y0': round((p['y0'] - Y0) * K, 2),
                'x1': round((p['x1'] - X0) * K, 2), 'y1': round((p['y1'] - Y0) * K, 2),
                'fill': fk, 'stroke': bool(col), 'lw': p['width'], 'types': t[:24], 'n': len(t)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'features ->', sys.argv[2])
