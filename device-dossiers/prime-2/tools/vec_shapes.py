"""Read the PRIME 2 top-panel vector drawing (Engine OS user guide v5.4.0, page 13) into shapes in panel mm.

usage: python3 -I tools/vec_shapes.py <guide pdf> <page 1-based> <out shapes.json>
Reads the page's paths with PyMuPDF get_drawings() (on-curve points only, so 4-bezier circles fit as circles).

Scale: the body's side edges are x 53.273 and 543.749 pt (490.476 pt) = published width 644.8 mm, so K = 1.314637 mm/pt.
Panel origin (mm 0,0) = rear-left corner of the main body's top face: pt (53.273, 133.92). The screen pod overhangs the
rear edge, so its y values are negative.
Output: circles (centre, diameter), rectangles (axis-aligned closed paths whose points sit on their bbox, with an estimated
corner radius) and filled glyph paths (legends), all in mm. Callout bubbles (dark discs of about 16.5 pt) and anything
inside them are dropped.
"""
import sys, json, math
import numpy as np

K = 644.8 / (543.749 - 53.273)
X0, Y0 = 53.273, 133.92
def mx(x): return (x - X0) * K
def my(y): return (y - Y0) * K

import pymupdf as fitz
pg = fitz.open(sys.argv[1])[int(sys.argv[2]) - 1]
P = []
for dr in pg.get_drawings():
    r = dr['rect']
    if not (r.y0 > 100 and r.y1 < 425): continue
    pts = []
    for it in dr['items']:
        if it[0] == 'l': pts += [it[1], it[2]]
        elif it[0] == 'c': pts += [it[1], it[4]]
        elif it[0] == 're': R = it[1]; pts += [R.tl, R.tr, R.br, R.bl]
        elif it[0] == 'qu': Q = it[1]; pts += [Q.ul, Q.ur, Q.lr, Q.ll]
    P.append({'x0': r.x0, 'y0': r.y0, 'x1': r.x1, 'y1': r.y1, 'w': r.width, 'h': r.height, 'types': ''.join(it[0] for it in dr['items']),
              'fill': list(dr['fill']) if dr.get('fill') is not None else None, 'pts': [[q.x, q.y] for q in pts]})
d = {'text': [{'text': s['text'], 'bbox': list(s['bbox']), 'size': s['size']} for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]}
isdark = lambda f: f is not None and max(f) < 0.2
bubbles = [p for p in P if isdark(p['fill']) and abs(p['w'] - p['h']) < 0.6 and 14.0 < p['w'] < 17.5]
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
        glyphs.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'fill': [round(v, 2) for v in p['fill']], 'n': len(p['types'])})
        continue
    n = len(p['types'])
    if n >= 4 and len(pts) >= 8 and p['w'] > 0.8 and abs(p['w'] - p['h']) < max(0.25, 0.04 * p['w']) and 'c' in p['types']:
        c = np.array([(p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2]); r = np.hypot(*(pts - c).T)
        if r.std() < 0.03 * r.mean() + 0.02:
            circles.append({'x': round(mx(c[0]), 2), 'y': round(my(c[1]), 2), 'dia': round(2 * r.mean() * K, 2), 'n': n})
            continue
    if p['w'] > 0.8 and p['h'] > 0.8 and len(pts) >= 4:
        onb = (np.minimum.reduce([abs(pts[:, 0] - p['x0']), abs(pts[:, 0] - p['x1']), abs(pts[:, 1] - p['y0']), abs(pts[:, 1] - p['y1'])]) < 0.15).mean()
        if onb > 0.45 or p['types'] in ('re', 'qu'):
            top = pts[abs(pts[:, 1] - p['y0']) < 0.05]; cr = (top[:, 0].min() - p['x0']) if len(top) else 0
            rects.append({'x': round(mx((p['x0'] + p['x1']) / 2), 2), 'y': round(my((p['y0'] + p['y1']) / 2), 2), 'w': round(p['w'] * K, 2), 'd': round(p['h'] * K, 2),
                          'r': round(max(0, cr) * K, 2), 'n': n, 'types': p['types'][:8], 'onb': round(float(onb), 2)})
            continue
    lines.append({'bbox': [round(mx(p['x0']), 2), round(my(p['y0']), 2), round(mx(p['x1']), 2), round(my(p['y1']), 2)], 'n': n, 'types': p['types'][:6]})

def dedup(items, keys, tol):
    out = []
    for it in sorted(items, key=lambda q: [q[k] for k in keys]):
        if out and all(abs(it[k] - out[-1][k]) <= tol for k in keys): out[-1]['dup'] = out[-1].get('dup', 1) + 1; continue
        out.append(dict(it))
    return out
circles = dedup(circles, ['x', 'y', 'dia'], 0.08)
rects = dedup(rects, ['x', 'y', 'w', 'd'], 0.08)
text = [{'text': s['text'], 'bbox': [round(mx(s['bbox'][0]), 2), round(my(s['bbox'][1]), 2), round(mx(s['bbox'][2]), 2), round(my(s['bbox'][3]), 2)], 'size_mm': round(s['size'] * K, 2)}
        for s in d['text'] if 100 < s['bbox'][1] < 425]
json.dump({'K_mm_per_pt': K, 'origin_pt': [X0, Y0], 'bubbles': [[round(mx((b['x0'] + b['x1']) / 2), 1), round(my((b['y0'] + b['y1']) / 2), 1)] for b in bubbles],
           'circles': circles, 'rects': rects, 'glyphs': glyphs, 'lines': lines, 'text': text}, open(sys.argv[3], 'w'), indent=0)
print(f'K={K:.6f} mm/pt; bubbles {len(bubbles)}; circles {len(circles)}; rects {len(rects)}; glyphs {len(glyphs)}; other {len(lines)}; text {len(text)}')
