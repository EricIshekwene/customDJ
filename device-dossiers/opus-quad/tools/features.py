"""Extract shapes (circles, rects, fills, lines) from the dumped dimension sheet (1:1, 2.834646 pt per mm) in panel mm.
usage: python3 -I features.py <dim.json> <out.json> <view>
view top: origin = rear-left of the 925.7 x 422.4 mm main body box (974.39, 948.56 pt); x right, y toward the DJ.
The sheet is drawn at 1:1: the 925.7 mm dimension line is 2623.97 pt long = 2.834646 pt/mm = 72/25.4."""
import json, sys
K = 72 / 25.4
views = {'top': (974.39, 948.56, (960, 700, 3620, 2160))}
d = json.load(open(sys.argv[1])); X0, Y0, box = views[sys.argv[3]]; out = []
for i, p in enumerate(d['paths']):
    if p['x0'] < box[0] or p['x1'] > box[2] or p['y0'] < box[1] or p['y1'] > box[3]: continue
    w, h = p['w'] / K, p['h'] / K
    t = p['types']; pts = p['pts']; closed = p['closed'] or (pts and pts[0] == pts[-1])
    circ = 'c' in t and abs(w - h) < 0.04 * max(w, h) + 0.1 and t.count('c') >= 4 and t.count('l') <= 4
    kind = 'circle' if circ else ('rect' if t in ('re', 'llll', 'lll', 'qu') or (closed and set(t) <= {'l', 'c'} and 'l' in t) else 'path')
    fill = p['fill']; fk = None
    if fill: fk = 'dark' if max(fill) < 0.3 else ('light' if min(fill) > 0.85 else 'mid')
    out.append({'i': i, 'kind': kind, 'x': round(((p['x0'] + p['x1']) / 2 - X0) / K, 2), 'y': round(((p['y0'] + p['y1']) / 2 - Y0) / K, 2),
                'w': round(w, 2), 'd': round(h, 2), 'x0': round((p['x0'] - X0) / K, 2), 'y0': round((p['y0'] - Y0) / K, 2), 'x1': round((p['x1'] - X0) / K, 2), 'y1': round((p['y1'] - Y0) / K, 2),
                'fill': fk, 'fillc': fill, 'stroke': p['color'], 'lw': p['width'], 'types': t[:24], 'n': len(t), 'closed': bool(closed)})
json.dump(out, open(sys.argv[2], 'w')); print(len(out), 'features ->', sys.argv[2])
