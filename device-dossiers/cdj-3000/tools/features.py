"""Extract shapes from the dumped manual cover drawing (DRI1586A p.1) in panel mm.
usage: python3 -I features.py work/p1.json work/features.json
Scale: body outline width 228.40 pt (centre line of the 1.0 pt outline, x 149.19..377.59) = published 329 mm
(1.440455 mm/pt). Origin = rear-left corner of the main top face (149.19, 117.99 pt); the screen hood sits at y < 0."""
import json, sys
K = 329.0 / (377.59 - 149.19); X0, Y0 = 149.19, 117.99
d = json.load(open(sys.argv[1])); out = []
for i, p in enumerate(d['paths']):
    w, h = p['w'] * K, p['h'] * K
    if w < 0.6 and h < 0.6: continue
    t = p['types']; closed = p['closed'] or (p['pts'] and p['pts'][0] == p['pts'][-1])
    circ = ('c' in t and abs(w - h) < 0.04 * max(w, h) + 0.1 and t.count('c') >= 4 and t.count('l') <= 4)
    kind = 'circle' if circ else ('rect' if (closed or t.endswith('l')) and 'l' in t else 'path')
    fill = p['fill']; fk = None
    if fill: fk = 'dark' if max(fill) < 0.3 else ('light' if min(fill) > 0.85 else 'mid')
    out.append({'i': i, 'kind': kind, 'x': round((p['x0'] + p['x1']) / 2 * K - X0 * K, 2), 'y': round((p['y0'] + p['y1']) / 2 * K - Y0 * K, 2),
                'x0': round((p['x0'] - X0) * K, 2), 'y0': round((p['y0'] - Y0) * K, 2), 'x1': round((p['x1'] - X0) * K, 2), 'y1': round((p['y1'] - Y0) * K, 2),
                'w': round(w, 2), 'd': round(h, 2), 'fill': fk, 'stroke': bool(p['color']), 'lw': p['width'], 'types': t[:24], 'n': len(t)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'features ->', sys.argv[2], 'k', K)
