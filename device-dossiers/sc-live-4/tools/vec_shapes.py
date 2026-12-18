"""Read the SC LIVE 4 top-panel vector drawing (Engine OS user guide v5.4.0, page 23) into shapes in panel mm.

usage: python3 -I vec_shapes.py <p23.json from pdf_vectors.py dump> <out shapes.json>
The dump is cached in /tmp/sc-live-4/p23.json (15,359 paths); do not re-dump it.

Scale: the outer silhouette spans x 44.28..555.54 pt (511.26 pt) = published width 718.8 mm, so K = 1.405939 mm/pt.
Panel origin (mm 0,0) = rear-left corner of the main body's top face: pt (44.28, 148.26). The screen pod overhangs the
rear edge, so its y values are negative.
Output: circles (centre, radius, points used), rectangles (axis-aligned polylines whose points sit on their bbox, with
an estimated corner radius) and the filled glyph paths (legends), all in mm. Callout bubbles (black discs of 15.3 pt) and
anything inside them are dropped.
"""
import sys, json, math
import numpy as np

K = 718.8 / (555.54 - 44.28)
X0, Y0 = 44.28, 148.26
def mx(x): return (x - X0) * K
def my(y): return (y - Y0) * K

d = json.load(open(sys.argv[1]))
P = [p for p in d['paths'] if p['y0'] > 95 and p['y1'] < 400]
bubbles = [p for p in P if p['fill'] == [0.0, 0.0, 0.0] and abs(p['w'] - p['h']) < 0.6 and 14.5 < p['w'] < 16]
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
        glyphs.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'fill': p['fill']})
        continue
    n = len(p['types'])
    if n >= 10 and len(pts) >= 10 and p['w'] > 0.8 and abs(p['w'] - p['h']) < max(0.25, 0.04 * p['w']):
        c = np.array([(p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2]); r = np.hypot(*(pts - c).T)
        if r.std() < 0.03 * r.mean() + 0.02:
            circles.append({'x': round(mx(c[0]), 2), 'y': round(my(c[1]), 2), 'dia': round(2 * r.mean() * K, 2), 'n': n, 'full': bool(p['w'] > 0)})
            continue
    if p['w'] > 0.8 and p['h'] > 0.8 and len(pts) >= 4:
        # points on the bbox edges (within 0.15 pt) or in rounded corners
        onb = (np.minimum.reduce([abs(pts[:, 0] - p['x0']), abs(pts[:, 0] - p['x1']), abs(pts[:, 1] - p['y0']), abs(pts[:, 1] - p['y1'])]) < 0.15).mean()
        if onb > 0.45 or p['types'] in ('re', 'qu'):
            # corner radius: distance along the top edge from x0 to the first point on y0
            top = pts[abs(pts[:, 1] - p['y0']) < 0.05]; cr = (top[:, 0].min() - p['x0']) if len(top) else 0
            rects.append({'x': round(mx((p['x0'] + p['x1']) / 2), 2), 'y': round(my((p['y0'] + p['y1']) / 2), 2), 'w': round(p['w'] * K, 2), 'd': round(p['h'] * K, 2),
                          'r': round(max(0, cr) * K, 2), 'n': n, 'types': p['types'][:8], 'onb': round(float(onb), 2)})
            continue
    lines.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'n': n})

# merge duplicate circles (same centre and radius drawn twice)
def dedup(items, keys, tol):
    out = []
    for it in sorted(items, key=lambda q: [q[k] for k in keys]):
        if out and all(abs(it[k] - out[-1][k]) <= tol for k in keys): out[-1]['dup'] = out[-1].get('dup', 1) + 1; continue
        out.append(dict(it))
    return out
circles = dedup(circles, ['x', 'y', 'dia'], 0.08)
rects = dedup(rects, ['x', 'y', 'w', 'd'], 0.08)
json.dump({'K_mm_per_pt': K, 'origin_pt': [X0, Y0], 'bubbles': len(bubbles), 'circles': circles, 'rects': rects, 'glyphs': glyphs, 'lines': lines}, open(sys.argv[2], 'w'), indent=0)
print(f'K={K:.6f} mm/pt; bubbles {len(bubbles)}; circles {len(circles)}; rects {len(rects)}; glyphs {len(glyphs)}; other {len(lines)}')
