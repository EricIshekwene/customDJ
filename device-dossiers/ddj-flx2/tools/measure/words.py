"""Group the small filled glyph paths of a manual page into words (legend text drawn as outlines), in mm.
usage: python3 -I tools/measure/words.py work/p12.json X0 Y0 S [xmin xmax ymin ymax]"""
import json, sys
a = sys.argv[1:]; d = json.load(open(a[0])); X0, Y0, S = map(float, a[1:4]); box = list(map(float, a[4:8])) if len(a) >= 8 else None
g = []
for p in d['paths']:
    if p['fill'] is None or p['color'] is not None: continue
    x0, y0, x1, y1 = (p['x0'] - X0) * S, (p['y0'] - Y0) * S, (p['x1'] - X0) * S, (p['y1'] - Y0) * S
    if max(x1 - x0, y1 - y0) > 4.5: continue
    g.append([x0, y0, x1, y1, 1])
changed = True
while changed:
    changed = False; out = []
    while g:
        b = g.pop()
        for o in out:
            if b[0] < o[2] + 0.9 and o[0] < b[2] + 0.9 and b[1] < o[3] - 0.3 and o[1] < b[3] - 0.3:
                o[0], o[1], o[2], o[3], o[4] = min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]), o[4] + b[4]; changed = True; break
        else: out.append(b)
    g = out
g.sort(key=lambda b: (round(b[1]), b[0]))
for b in g:
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    if box and not (box[0] <= cx <= box[1] and box[2] <= cy <= box[3]): continue
    print(f'word c=({cx:7.2f},{cy:7.2f}) w={b[2] - b[0]:6.2f} h={b[3] - b[1]:5.2f} glyphs={b[4]}')
