"""List shapes on the manual's top drawing (DRI1300A p.7) in panel mm.
usage: python3 -I p7_shapes.py <page.json> [kind] [--frame X0,Y0,X1]   kind: circles | rects | text | all
(rear page p.6: --frame 38.27,118.77,491.81, x is then measured from the viewer's left = x_rear_view)
Scale: body outline 61.226..442.575 pt = published width 333 mm; origin = rear-left corner of the top face (61.226, 69.979 pt)."""
import json, sys, math
d = json.load(open(sys.argv[1])); kind = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 'all'
X0, Y0, X1 = 61.226, 69.979, 442.575
if '--frame' in sys.argv: X0, Y0, X1 = map(float, sys.argv[sys.argv.index('--frame') + 1].split(','))
K = 333.0 / (X1 - X0)
def mm(x, y): return ((x - X0) * K, (y - Y0) * K)
def col(c): return None if c is None else '#%02x%02x%02x' % tuple(int(v * 255) for v in c)
rows = []
for p in d['paths']:
    cx, cy = mm((p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2); w, h = p['w'] * K, p['h'] * K
    t = p['types']
    if kind in ('circles', 'all') and set(t) == {'c'} and abs(w - h) < 0.15 * max(w, h, 0.01) and w > 0.8:
        rows.append(('C', round(cx, 2), round(cy, 2), round(w, 2), round(h, 2), t[:12], col(p['fill']), col(p['color']), p['width']))
    elif kind in ('rects', 'all') and (t == 're' or t in ('lclclclc', 'clclclcl', 'llll', 'lllll')) and w > 0.8 and h > 0.8:
        rows.append(('R', round(cx, 2), round(cy, 2), round(w, 2), round(h, 2), t[:12], col(p['fill']), col(p['color']), p['width']))
if kind in ('text', 'all'):
    for s in d['text']:
        x0, y0 = mm(s['bbox'][0], s['bbox'][1]); x1, y1 = mm(s['bbox'][2], s['bbox'][3])
        rows.append(('T', round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2), round(x1 - x0, 2), round(y1 - y0, 2), s['text'], s['size'], s['color'], None))
rows.sort(key=lambda r: (round(r[2] / 4), r[1]))
for r in rows: print(*r, sep='\t')
