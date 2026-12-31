"""Read the PRIME 4 / 4+ top-panel vector drawing (Engine OS user guide v5.4.0, page 6) into shapes in panel mm.

usage: python3 -I vec_shapes.py <p6.json from ../../tools/pdf_vectors.py dump> <out shapes.json>

Scale: the page artwork was placed with a non-uniform scale: every circle on the page (jogs, knobs and even the callout
bubbles, 482 of them) is drawn 1.0161 times wider than tall. So x and y get separate factors:
  KX = published width 728.47 mm / outer shell width 465.105 pt (x 64.729..529.834) = 1.566248 mm/pt
  KY = KX * 1.0161 = 1.591465 mm/pt
Panel origin (mm 0,0) = rear-left corner of the top face: pt (64.729, 212.153) (rear edge of the top plates).
The screen housing overhangs the rear, so its y values are negative.
Output: circles (centre, diameter, points used), rectangles (axis-aligned paths whose points sit on their bbox, with an
estimated corner radius), the filled glyph paths (legends) and other line paths, all in mm. Callout bubbles are dropped.
"""
import sys, json, math
import numpy as np

KX = 728.47 / (529.834 - 64.729)
KY = KX * 1.0161
X0, Y0 = 64.729, 212.153
def mx(x): return (x - X0) * KX
def my(y): return (y - Y0) * KY

d = json.load(open(sys.argv[1]))
P = [p for p in d['paths'] if p['y0'] > 170 and p['y1'] < 490]
def is_bubble(p):
    f, c = p['fill'], p['color']
    if f and abs(f[0] - 0.137) < 0.004 and abs(p['w'] - p['h']) < 0.6 and 12 < p['w'] < 15.5: return True
    if c and c[0] == 1.0 and c[1] == 1.0 and abs(p['w'] - p['h']) < 0.6 and 12 < p['w'] < 15.5: return True
    return False

circles, rects, glyphs, lines = [], [], [], []
for p in P:
    if is_bubble(p): continue
    pts = np.array(p['pts'], float) if p['pts'] else np.zeros((0, 2))
    filled = p['fill'] is not None and p['fill'] != [1.0, 1.0, 1.0]
    n = len(p['types'])
    if n >= 4 and len(pts) >= 8 and p['w'] > 0.8 and abs(p['w'] / max(p['h'], 1e-6) - 1.0161) < 0.02 and set(p['types']) <= {'c', 'l'}:
        c = np.array([(p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2])
        on = np.concatenate([pts[0::4], pts[3::4]]) if set(p['types']) == {'c'} else pts  # on-curve points only
        q = (on - c) / [p['w'] / 2, p['h'] / 2]; r = np.hypot(*q.T)
        if r.std() < 0.03:
            circles.append({'x': round(mx(c[0]), 2), 'y': round(my(c[1]), 2), 'dia': round(p['w'] * KX, 2), 'n': n, 'filled': filled})
            continue
    if filled:
        glyphs.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'fill': [round(v, 3) for v in p['fill']]})
        continue
    if p['w'] > 0.8 and p['h'] > 0.8 and len(pts) >= 4:
        onb = (np.minimum.reduce([abs(pts[:, 0] - p['x0']), abs(pts[:, 0] - p['x1']), abs(pts[:, 1] - p['y0']), abs(pts[:, 1] - p['y1'])]) < 0.15).mean()
        if onb > 0.45 or p['types'] in ('re', 'qu'):
            top = pts[abs(pts[:, 1] - p['y0']) < 0.05]; cr = (top[:, 0].min() - p['x0']) if len(top) else 0
            rects.append({'x': round(mx((p['x0'] + p['x1']) / 2), 2), 'y': round(my((p['y0'] + p['y1']) / 2), 2), 'w': round(p['w'] * KX, 2), 'd': round(p['h'] * KY, 2),
                          'r': round(max(0, cr) * KX, 2), 'n': n, 'types': p['types'][:8], 'onb': round(float(onb), 2)})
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
json.dump({'KX_mm_per_pt': KX, 'KY_mm_per_pt': KY, 'origin_pt': [X0, Y0], 'circles': circles, 'rects': rects, 'glyphs': glyphs, 'lines': lines}, open(sys.argv[2], 'w'), indent=0)
print(f'KX={KX:.6f} KY={KY:.6f} mm/pt; circles {len(circles)}; rects {len(rects)}; glyphs {len(glyphs)}; other {len(lines)}')
