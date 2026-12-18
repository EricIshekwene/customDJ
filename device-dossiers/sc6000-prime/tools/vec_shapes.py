"""Read the SC6000 top-panel vector drawing (Engine OS user guide v5.4.0, page 11) into shapes in panel mm.

usage: python3 -I vec_shapes.py <p11.json from pdf_vectors.py dump> <out shapes.json>
The dump is cached in /tmp/sc6000-prime/p11.json (4,247 paths).

Scale: the outer silhouette spans x 312.84..531.96 pt (219.12 pt) = published width 319.5 mm, so K = 1.458105 mm/pt.
Check: the drawn depth 173.94..491.58 pt (317.64 pt) then measures 463.15 mm against the published 463.3 mm (-0.03 %).
Panel origin (mm 0,0) = rear-left corner of the plan outline: pt (312.84, 173.94). The rear part of the plan is the tilted
screen panel (y 0..174.4 mm), then an 8.5 mm junction band, then the flat deck plate (y 182.9..463.15 mm).
Output: circles (centre, diameter), rectangles (axis-aligned paths whose points sit on their bbox, with an estimated
corner radius), filled glyph paths (legends) and the other strokes, all in mm. Callout bubbles (black discs of 18.3 pt)
and anything inside them are dropped.
"""
import sys, json, math
import numpy as np

X0, X1, Y0 = 312.84, 531.96, 173.94
K = 319.5 / (X1 - X0)
def mx(x): return (x - X0) * K
def my(y): return (y - Y0) * K

d = json.load(open(sys.argv[1]))
P = [p for p in d['paths'] if p['y0'] > 160 and p['y1'] < 500 and p['x0'] > 300]
bubbles = [p for p in P if p['fill'] == [0.0, 0.0, 0.0] and abs(p['w'] - p['h']) < 0.6 and 17 < p['w'] < 19.5]
def in_bubble(p):
    cx, cy = (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2
    for b in bubbles:
        bx, by, r = (b['x0'] + b['x1']) / 2, (b['y0'] + b['y1']) / 2, b['w'] / 2
        if math.hypot(cx - bx, cy - by) < r - 0.3 and p['w'] < b['w'] and p['h'] < b['h']: return True
    return False

circles, rects, glyphs, lines = [], [], [], []
for p in P:
    if p in bubbles or in_bubble(p): continue
    pts = np.array(p['pts'], float) if p['pts'] else np.zeros((0, 2))
    if p['fill'] is not None and p['fill'] != [1.0, 1.0, 1.0]:
        glyphs.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'fill': [round(v, 3) for v in p['fill']], 'n': len(p['types'])})
        continue
    n = len(p['types'])
    if n >= 4 and len(pts) >= 8 and p['w'] > 0.8 and abs(p['w'] - p['h']) < max(0.25, 0.04 * p['w']) and set(p['types']) <= {'c', 'l'} and p['types'].count('c') >= 4:
        # bezier arcs: only the segment end points lie on the circle (every item adds p1, c1, c2, p2)
        c = np.array([(p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2]); ends = pts[[i for i in range(len(pts)) if i % 4 in (0, 3)]] if p['types'].count('l') == 0 else pts
        r = np.hypot(*(ends - c).T)
        if r.std() < 0.05 * r.mean() + 0.03:
            circles.append({'x': round(mx(c[0]), 2), 'y': round(my(c[1]), 2), 'dia': round(2 * r.mean() * K, 2), 'n': n, 'w': round(p['width'] or 0, 3)})
            continue
    if p['w'] > 0.8 and p['h'] > 0.8 and len(pts) >= 4:
        onb = (np.minimum.reduce([abs(pts[:, 0] - p['x0']), abs(pts[:, 0] - p['x1']), abs(pts[:, 1] - p['y0']), abs(pts[:, 1] - p['y1'])]) < 0.15).mean()
        if onb > 0.45 or p['types'] in ('re', 'qu'):
            top = pts[abs(pts[:, 1] - p['y0']) < 0.05]; cr = (top[:, 0].min() - p['x0']) if len(top) else 0
            rects.append({'x': round(mx((p['x0'] + p['x1']) / 2), 2), 'y': round(my((p['y0'] + p['y1']) / 2), 2), 'w': round(p['w'] * K, 2), 'd': round(p['h'] * K, 2),
                          'r': round(max(0, cr) * K, 2), 'n': n, 'types': p['types'][:10], 'onb': round(float(onb), 2)})
            continue
    lines.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'n': n, 'types': p['types'][:10]})

def dedup(items, keys, tol):
    out = []
    for it in sorted(items, key=lambda q: [q[k] for k in keys]):
        if out and all(abs(it[k] - out[-1][k]) <= tol for k in keys): out[-1]['dup'] = out[-1].get('dup', 1) + 1; continue
        out.append(dict(it))
    return out
circles = dedup(circles, ['x', 'y', 'dia'], 0.08)
rects = dedup(rects, ['x', 'y', 'w', 'd'], 0.08)
bub = [{'x': round(mx((b['x0'] + b['x1']) / 2), 2), 'y': round(my((b['y0'] + b['y1']) / 2), 2)} for b in bubbles]
json.dump({'K_mm_per_pt': K, 'origin_pt': [X0, Y0], 'bubbles': bub, 'circles': circles, 'rects': rects, 'glyphs': glyphs, 'lines': lines}, open(sys.argv[2], 'w'), indent=0)
print(f'K={K:.6f} mm/pt; bubbles {len(bubbles)}; circles {len(circles)}; rects {len(rects)}; glyphs {len(glyphs)}; other {len(lines)}')
