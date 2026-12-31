"""Turn the refined render pixels (work/top_px.json) into top-face mm, with a perspective correction.
Measuring source: raw/diagrams/serato_top-down-flat-xl.jpg (1800x1200). Body edges at top-face level: x 101.5..1701 px,
rear edge y 174.5 px -> K = 1599.5/542 px/mm. The render is a perspective view from about 1.1 m above the top face, centred
near (900,600) px, so a feature measured at height h above the face is pushed outward by (H/(H-h)); we undo that.
Writes work/top_mm.json and prints the table."""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
K = 1599.5 / 542.0; OX, OY = 101.5, 174.5
CXPX, CYPX = 900.0, 600.0
H = 1100.0
def to_mm(px, py, h=0.0):
    f = (H - h) / H
    px = CXPX + (px - CXPX) * f; py = CYPX + (py - CYPX) * f
    return (px - OX) / K, (py - OY) / K
HEIGHT = {'pad': 2.5, 'key': 1.5, 'knob': 19.0, 'browse': 22.0, 'autoloop': 13.0, 'cap': 12.0}
def hkind(name):
    n = name.split('.')[1]
    if n.startswith('pad'): return 'pad'
    if n in ('browse',): return 'browse'
    if n == 'autoloop': return 'autoloop'
    if n in ('pitch', 'fader_1', 'fader_2', 'crossfader'): return 'cap'
    return None
d = json.load(open(os.path.join(ROOT, 'work/top_px.json')))
out = {}
for name, it in d.items():
    hk = hkind(name)
    if it['kind'] == 'circle':
        if 'px' not in it: continue
        cx, cy, r = it['px']; h = HEIGHT[hk or 'knob']
        x, y = to_mm(cx, cy, h); f = (H - h) / H
        out[name] = {'kind': 'circle', 'x': round(x, 1), 'y': round(y, 1), 'dia_top': round(2 * r * f / K, 1), 'h_assumed': h}
    else:
        box = it.get('px_cc') or it.get('px')
        if not box: continue
        h = HEIGHT[hk or 'key']
        x0, y0 = to_mm(box[0], box[1], h); x1, y1 = to_mm(box[2], box[3], h)
        out[name] = {'kind': 'rect', 'x': round((x0 + x1) / 2, 1), 'y': round((y0 + y1) / 2, 1), 'w': round(x1 - x0, 1), 'd': round(y1 - y0, 1), 'h_assumed': h,
                     'from': 'px_cc' if it.get('px_cc') else 'px'}
json.dump(out, open(os.path.join(ROOT, 'work/top_mm.json'), 'w'), indent=1)
for k, v in out.items():
    print(k, v)
