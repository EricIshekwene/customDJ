"""List the vector paths of a manual page in mm (top frame), for reading controls off the drawing.
usage: python3 -I tools/measure/shapes.py work/p12.json X0 Y0 S [xmin xmax ymin ymax] [--min 1.0]
X0, Y0 = rear-left corner of the body in pt; S = mm per pt. Prints centre, size, path types, fill/stroke and width."""
import json, sys
a = sys.argv[1:]
mn = float(a[a.index('--min') + 1]) if '--min' in a else 1.0
a = [v for i, v in enumerate(a) if v != '--min' and (i == 0 or a[i - 1] != '--min')]
d = json.load(open(a[0])); X0, Y0, S = map(float, a[1:4])
box = list(map(float, a[4:8])) if len(a) >= 8 else None
def hx(c): return None if c is None else '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)
rows = []
for p in d['paths']:
    x0, y0, x1, y1 = (p['x0'] - X0) * S, (p['y0'] - Y0) * S, (p['x1'] - X0) * S, (p['y1'] - Y0) * S
    w, h = x1 - x0, y1 - y0
    if max(w, h) < mn: continue
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if box and not (box[0] <= cx <= box[1] and box[2] <= cy <= box[3]): continue
    rows.append((round(cy, 1), round(cx, 1), w, h, p))
rows.sort(key=lambda r: (r[0], r[1]))
for cy, cx, w, h, p in rows:
    print(f'c=({cx:7.2f},{cy:7.2f}) w={w:6.2f} h={h:6.2f} [{p["x0"]:.2f},{p["y0"]:.2f}] {p["types"][:18]:18s} fill={hx(p["fill"])} stroke={hx(p["color"])} lw={p["width"] if p["width"] is None else round(p["width"] * S, 2)}')
