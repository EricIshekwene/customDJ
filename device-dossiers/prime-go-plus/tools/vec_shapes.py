"""Read the portable unit's top-panel vector drawing into shapes in panel mm.

usage: python3 -I vec_shapes.py <dump.json from ../../tools/pdf_vectors.py dump> <out shapes.json> [q4|p18]
Default drawing q4 = GO+ quickstart v1.1 p.4 (13,296 paths). p18 = Engine OS user guide v5.4.0 p.18 (original GO art).
Scale: the outer body outline spans the published width 411 mm. q4: x 44.34..353.76 pt (309.42 pt) -> K = 1.328292 mm/pt,
origin (mm 0,0) = rear-left corner of the outline, pt (44.34, 97.92).
Output: circles (centre, dia), axis-aligned rectangles (centre, w, d, corner radius), filled glyph boxes (legends) and other
paths, all in mm. Callout bubbles (black discs) are dropped.
"""
import sys, json, math
import numpy as np

CAL = {'q4': {'x0': 44.34, 'x1': 353.76, 'y0': 97.92, 'yb': (90, 320), 'bub': (14.5, 17.0)},
       'p18': {'x0': 64.68, 'x1': 536.04, 'y0': 160.5, 'yb': (150, 450), 'bub': (20.0, 27.0)}}
which = sys.argv[3] if len(sys.argv) > 3 else 'q4'
cal = CAL[which]
K = 411.0 / (cal['x1'] - cal['x0'])
X0, Y0 = cal['x0'], cal['y0']
def mx(x): return (x - X0) * K
def my(y): return (y - Y0) * K

d = json.load(open(sys.argv[1]))
P = [p for p in d['paths'] if p['y0'] > cal['yb'][0] and p['y1'] < cal['yb'][1]]
bubbles = [p for p in P if p['fill'] is not None and max(p['fill']) < 0.2 and abs(p['w'] - p['h']) < 0.8 and cal['bub'][0] < p['w'] < cal['bub'][1]]
circles, rects, glyphs, lines = [], [], [], []
for p in P:
    if p in bubbles: continue
    pts = np.array(p['pts'], float) if p['pts'] else np.zeros((0, 2))
    if p['fill'] is not None and p['fill'] != [1.0, 1.0, 1.0] and p['color'] is None:
        glyphs.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'fill': p['fill'], 'n': len(p['types'])})
        continue
    n = len(p['types'])
    if n >= 4 and len(pts) >= 4 and p['w'] > 0.5 and abs(p['w'] - p['h']) < max(0.25, 0.04 * p['w']) and 'c' in p['types']:
        c = np.array([(p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2]); r = np.hypot(*(pts - c).T)
        on = r[r > 0.85 * r.max()]
        if len(on) >= 4 and on.std() < 0.05 * on.mean() + 0.02:
            circles.append({'x': round(mx(c[0]), 2), 'y': round(my(c[1]), 2), 'dia': round(p['w'] * K, 2), 'n': n, 'fill': p['fill'], 'lw': p['width']})
            continue
    if p['w'] > 0.8 and p['h'] > 0.8 and len(pts) >= 4:
        onb = (np.minimum.reduce([abs(pts[:, 0] - p['x0']), abs(pts[:, 0] - p['x1']), abs(pts[:, 1] - p['y0']), abs(pts[:, 1] - p['y1'])]) < 0.15).mean()
        if onb > 0.45 or p['types'] in ('re', 'qu'):
            top = pts[abs(pts[:, 1] - p['y0']) < 0.05]; cr = (top[:, 0].min() - p['x0']) if len(top) else 0
            rects.append({'x': round(mx((p['x0'] + p['x1']) / 2), 2), 'y': round(my((p['y0'] + p['y1']) / 2), 2), 'w': round(p['w'] * K, 2), 'd': round(p['h'] * K, 2),
                          'r': round(max(0, cr) * K, 2), 'n': n, 'types': p['types'][:8], 'onb': round(float(onb), 2), 'fill': p['fill'], 'lw': p['width']})
            continue
    lines.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'n': n, 'types': p['types'][:10], 'lw': p['width'], 'fill': p['fill']})

def dedup(items, keys, tol):
    out = []
    for it in sorted(items, key=lambda q: [q[k] for k in keys]):
        if out and all(abs(it[k] - out[-1][k]) <= tol for k in keys): out[-1]['dup'] = out[-1].get('dup', 1) + 1; continue
        out.append(dict(it))
    return out
circles = dedup(circles, ['x', 'y', 'dia'], 0.08)
rects = dedup(rects, ['x', 'y', 'w', 'd'], 0.08)
json.dump({'drawing': which, 'K_mm_per_pt': K, 'origin_pt': [X0, Y0], 'bubbles': len(bubbles), 'circles': circles, 'rects': rects, 'glyphs': glyphs, 'lines': lines}, open(sys.argv[2], 'w'), indent=0)
print(f'{which}: K={K:.6f} mm/pt; depth {(cal.get("yb1", 0))}; bubbles {len(bubbles)}; circles {len(circles)}; rects {len(rects)}; glyphs {len(glyphs)}; other {len(lines)}')
