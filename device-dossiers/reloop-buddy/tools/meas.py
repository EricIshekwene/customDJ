"""Read the Buddy manual's page-3 vector drawing in mm (top panel frame: origin rear-left of the top face).

usage: python3 -I tools/meas.py <work/p3.json> circles|rects|text|box x0 x1 y0 y1 [minsize]
Scale: the body outline path (451.923 x 315.629 pt) is set to the published depth 220 mm -> 0.697021 mm per pt.
"""
import json, sys
X0, Y0 = 57.452, 53.663
S = 220.0 / 315.629

def load(p):
    d = json.load(open(p))
    return d

def mm(r):
    return dict(x0=round((r['x0'] - X0) * S, 2), y0=round((r['y0'] - Y0) * S, 2), x1=round((r['x1'] - X0) * S, 2), y1=round((r['y1'] - Y0) * S, 2),
                cx=round(((r['x0'] + r['x1']) / 2 - X0) * S, 2), cy=round(((r['y0'] + r['y1']) / 2 - Y0) * S, 2), w=round(r['w'] * S, 2), h=round(r['h'] * S, 2))

def col(c):
    return '-' if c is None else '%.2f' % c[0]

if __name__ == '__main__':
    d = load(sys.argv[1]); mode = sys.argv[2]
    xa, xb, ya, yb = map(float, sys.argv[3:7]) if len(sys.argv) > 6 else (-20, 340, -20, 240)
    mins = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
    seen = set()
    if mode == 'text':
        for t in d['text']:
            b = t['bbox']; x = ((b[0] + b[2]) / 2 - X0) * S; y = ((b[1] + b[3]) / 2 - Y0) * S
            if xa <= x <= xb and ya <= y <= yb: print(round(x, 2), round(y, 2), round(t['size'] * S, 2), repr(t['text']))
        sys.exit()
    rows = []
    for r in d['paths']:
        m = mm(r)
        if not (m['x0'] >= xa and m['x1'] <= xb and m['y0'] >= ya and m['y1'] <= yb): continue
        if max(m['w'], m['h']) < mins: continue
        circ = r['types'].startswith('cccc') and len(r['types']) <= 5 and abs(r['w'] - r['h']) < 0.3
        if mode == 'circles' and not circ: continue
        if mode == 'rects' and circ: continue
        k = (m['cx'], m['cy'], m['w'], m['h'], col(r['fill']), col(r['color']))
        if k in seen: continue
        seen.add(k); rows.append((m['cy'], m['cx'], m['w'], m['h'], r['types'][:14], 'F' + col(r['fill']), 'S' + col(r['color']), r['width']))
    for row in sorted(rows): print(row)
