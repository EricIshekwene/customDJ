"""Read the X1850 top-panel vector drawing (user guide v1.4 p.6, dumped with ../../tools/pdf_vectors.py) in mm.

usage: python3 -I vec_measure.py <p6.json> circles|rects|lines|all [x0 y0 x1 y1 mm window]
Frame: outer body outline x 98.392..298.041 pt (= published width 310.9 mm), rear edge y 88.859 pt.
Callout discs (13.56 pt, white rim) are skipped."""
import sys, json
X0, Y0, X1 = 98.392, 88.859, 298.041
S = 310.9 / (X1 - X0)  # mm per pt
d = json.load(open(sys.argv[1])); mode = sys.argv[2]
win = [float(v) for v in sys.argv[3:7]] if len(sys.argv) >= 7 else [-50, -50, 400, 500]


def callout(p):
    f, c = p.get('fill'), p.get('color')
    return f is not None and abs(f[0] - 0.1367) < 0.01 and c is not None and min(c) > 0.95 and 11.5 < p['w'] < 15


def mm(p):
    return dict(cx=round(((p['x0'] + p['x1']) / 2 - X0) * S, 2), cy=round(((p['y0'] + p['y1']) / 2 - Y0) * S, 2),
                w=round(p['w'] * S, 2), d=round(p['h'] * S, 2))


def col(c): return '-' if c is None else '%.2f' % c[0]


P = [p for p in d['paths'] if not callout(p)]
out = []
for p in P:
    m = mm(p)
    if not (win[0] <= m['cx'] <= win[2] and win[1] <= m['cy'] <= win[3]): continue
    circ = p['types'].startswith('cccc') and abs(p['w'] - p['h']) < 0.25 * max(p['w'], 0.1) and p['w'] > 0.5
    if mode in ('circles', 'all') and circ: out.append(('C', m, p))
    elif mode in ('rects', 'all') and not circ and (m['w'] > 1.0 and m['d'] > 1.0): out.append(('R', m, p))
    elif mode in ('lines', 'all') and not circ and (m['w'] <= 1.0 or m['d'] <= 1.0) and max(m['w'], m['d']) > 3: out.append(('L', m, p))
if mode == 'circles':
    cl = []
    for k, m, p in out:
        for c in cl:
            if abs(c['cx'] - m['cx']) < 0.5 and abs(c['cy'] - m['cy']) < 0.5: c['dias'].add((round(m['w'], 2), col(p['fill']), col(p['color']))); break
        else: cl.append(dict(cx=m['cx'], cy=m['cy'], dias={(round(m['w'], 2), col(p['fill']), col(p['color']))}))
    for c in sorted(cl, key=lambda c: (round(c['cy']), c['cx'])):
        ds = sorted(c['dias'], reverse=True)
        print(c['cx'], c['cy'], ' '.join(f'{a}{"f" + b if b != "-" else ""}{"s" + e if e != "-" else ""}' for a, b, e in ds[:9]))
else:
    seen = set()
    for k, m, p in sorted(out, key=lambda t: (round(t[1]['cy']), t[1]['cx'])):
        key = (k, round(m['cx'], 1), round(m['cy'], 1), round(m['w'], 1), round(m['d'], 1))
        if key in seen: continue
        seen.add(key); print(k, m['cx'], m['cy'], m['w'], m['d'], p['types'][:14], 'f' + col(p['fill']), 's' + col(p['color']), p['width'])
