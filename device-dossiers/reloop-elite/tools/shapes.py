"""List classified shapes of the p.14 drawing in mm (circles, rounded rects, rects) inside a region.
usage: python3 -I tools/shapes.py <work/v14.json> x0 y0 x1 y1 [minsize_mm] [kinds=circle,rrect,rect,other]"""
import sys, json
OX, OY, K = 71.007, 101.828, 290.0 / 467.433
d = json.load(open(sys.argv[1])); x0, y0, x1, y1 = map(float, sys.argv[2:6])
mn = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
kinds = sys.argv[7].split(',') if len(sys.argv) > 7 else ['circle', 'rrect', 'rect', 'other']
def col(c): return None if c is None else '%.2f' % c[0]
rows = []
for p in d['paths']:
    if p['width'] == 1.0 and p['color'] and not p['fill']: continue  # section overlay boxes
    X0, Y0, X1, Y1 = (p['x0'] - OX) * K, (p['y0'] - OY) * K, (p['x1'] - OX) * K, (p['y1'] - OY) * K
    cx, cy, w, h = (X0 + X1) / 2, (Y0 + Y1) / 2, X1 - X0, Y1 - Y0
    if not (x0 <= cx <= x1 and y0 <= cy <= y1) or max(w, h) < mn: continue
    t = p['types']
    if set(t) == {'c'} and abs(w - h) < 0.04 * max(w, h): k = 'circle'
    elif t in ('lclclclc', 'clclclcl') or (t.count('c') == 4 and t.count('l') == 4): k = 'rrect'
    elif t == 're' or (set(t) == {'l'} and len(t) in (3, 4)): k = 'rect'
    else: k = 'other'
    if k not in kinds: continue
    rows.append((k, cx, cy, w, h, t[:12], col(p['fill']), col(p['color']), p['width'], p['i']))
rows.sort(key=lambda r: (r[2], r[1]))
for r in rows: print('%-6s c %7.2f %7.2f  wh %6.2f %6.2f  %-12s fill %s stroke %s w %s  #%d' % r)
print(len(rows), 'shapes')
