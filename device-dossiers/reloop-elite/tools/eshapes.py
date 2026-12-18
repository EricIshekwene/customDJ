"""List classified shapes of an elevation on manual p.15 in mm (x from the viewer's left, z up from the desk).
usage: python3 -I tools/eshapes.py <front|rear> x0 z0 x1 z1 [minsize_mm] [kinds]"""
import sys, json, os
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
which = sys.argv[1]; x0, z0, x1, z1 = map(float, sys.argv[2:6])
mn = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
kinds = sys.argv[7].split(',') if len(sys.argv) > 7 else ['circle', 'rrect', 'rect', 'other']
K = 290.0 / 457.761; OX = 61.671; BASE = 239.56 if which == 'front' else float(os.environ.get('REAR_BASE', '451.03'))
YR = (60, 250) if which == 'front' else (280, 460)
d = json.load(open(os.path.join(DEV, 'work/v15.json')))
def col(c): return None if c is None else '%.2f' % c[0]
rows = []
for p in d['paths']:
    if not (YR[0] <= p['y0'] and p['y1'] <= YR[1]): continue
    X0, X1 = (p['x0'] - OX) * K, (p['x1'] - OX) * K; Za, Zb = (BASE - p['y1']) * K, (BASE - p['y0']) * K
    cx, cz, w, h = (X0 + X1) / 2, (Za + Zb) / 2, X1 - X0, Zb - Za
    if not (x0 <= cx <= x1 and z0 <= cz <= z1) or max(w, h) < mn: continue
    t = p['types']
    if set(t) == {'c'} and abs(w - h) < 0.04 * max(w, h): k = 'circle'
    elif t.count('c') == 4 and t.count('l') == 4: k = 'rrect'
    elif t == 're' or (set(t) == {'l'} and len(t) in (3, 4)): k = 'rect'
    else: k = 'other'
    if k not in kinds: continue
    rows.append((k, cx, cz, w, h, t[:12], col(p['fill']), col(p['color']), p['width'] or 0, p['i']))
rows.sort(key=lambda r: (-r[2], r[1]))
for r in rows: print('%-6s c %7.2f %7.2f  wh %6.2f %6.2f  %-12s fill %s stroke %s w %.2f  #%d' % r)
print(len(rows), 'shapes')
