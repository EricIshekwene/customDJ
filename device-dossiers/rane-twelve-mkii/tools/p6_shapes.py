"""List the closed shapes of the p.6 top drawing in panel mm (scaled by the published 368 mm width), outside the
platter, without the numbered callouts. usage: python3 -I p6_shapes.py work/p6.json [min_size_mm]"""
import json, sys, math
d = json.load(open(sys.argv[1])); mins = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
X0, X1, Y0, Y1 = 204.093, 361.133, 200.213, 375.214
K = 368.0 / (X1 - X0)
CX, CY = ((210.469 + 354.773) / 2 - X0) * K, ((225.377 + 369.618) / 2 - Y0) * K
seen = set(); rows = []
callouts = []
for p in d['paths']:
    x0, y0, x1, y1 = (p['x0'] - X0) * K, (p['y0'] - Y0) * K, (p['x1'] - X0) * K, (p['y1'] - Y0) * K
    w, h = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if not (-2 < cx < 370 and -2 < cy < 412): continue
    if p['fill'] and abs(w - 27.57) < 0.3 and abs(h - 27.56) < 0.3: callouts.append((cx, cy)); continue
    if max(w, h) < mins: continue
    if math.hypot(cx - CX, cy - CY) < 175 and max(w, h) < 20 and math.hypot(cx - CX, cy - CY) > 140: continue  # platter dots
    key = (round(cx, 1), round(cy, 1), round(w, 1), round(h, 1))
    if key in seen: continue
    seen.add(key)
    rows.append((cy, cx, w, h, p['types'][:12], 'F' if p['fill'] else 'S', p.get('width')))
print('platter centre', round(CX, 2), round(CY, 2), 'K', K)
print('callouts', [(round(a, 1), round(b, 1)) for a, b in callouts])
for cy, cx, w, h, t, f, lw in sorted(rows):
    print(f'{cx:7.2f} {cy:7.2f}  {w:6.2f} x {h:6.2f}  {t:12s} {f} {lw}')
