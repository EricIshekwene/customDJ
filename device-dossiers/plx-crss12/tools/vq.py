"""Query the dumped vector paths of a manual page (pdf_vectors.py dump json) in mm.
usage: python3 -I vq.py <page.json> <scale mm/pt> <origin_x_pt> <origin_y_pt> <x0> <y0> <x1> <y1> [--min W] [--max W] [--types re] [--all]
Prints every path whose bbox lies inside the mm window (x right, y down from the origin), with centre, size,
types, fill and stroke, skipping the white halo and red callout strokes unless --all."""
import sys, json
a = sys.argv[1:]
d = json.load(open(a[0])); k = float(a[1]); ox, oy = float(a[2]), float(a[3]); X0, Y0, X1, Y1 = map(float, a[4:8])
mn = float(a[a.index('--min') + 1]) if '--min' in a else 0; mx = float(a[a.index('--max') + 1]) if '--max' in a else 1e9
ty = a[a.index('--types') + 1] if '--types' in a else None; allp = '--all' in a
def col(c): return None if c is None else '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)
rows = []
for i, p in enumerate(d['paths']):
    x0, y0, x1, y1 = (p['x0'] - ox) * k, (p['y0'] - oy) * k, (p['x1'] - ox) * k, (p['y1'] - oy) * k
    if x0 < X0 or y0 < Y0 or x1 > X1 or y1 > Y1: continue
    w, h = x1 - x0, y1 - y0
    if max(w, h) < mn or max(w, h) > mx: continue
    c, f = col(p['color']), col(p['fill'])
    if not allp and (c in ('#ffffff', '#ed1c24') or (c and c.startswith('#ed'))) and not f: continue
    if not allp and c and c[1:3] in ('ed', 'e5', 'e6') and int(c[3:5], 16) < 60: continue
    if ty and ty not in p['types']: continue
    rows.append((round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2), round(w, 2), round(h, 2), p['types'][:24], f, c, p['width'] and round(p['width'] * k, 3), i))
rows.sort(key=lambda r: (r[1], r[0]))
for r in rows: print(*r)
print(len(rows), 'paths', file=sys.stderr)
