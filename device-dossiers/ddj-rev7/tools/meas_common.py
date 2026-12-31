"""Shared helpers for reading the DDJ-REV7 manual page 12 top drawing (vector) in mm.
Frame: body outline path x 69.57..443.76 pt, y 184.50..369.55 pt (corner r 2.56 pt).
Scale: published width 732 mm / 374.19 pt = 1.95623 mm per pt (tag drw)."""
import json, math, sys
X0, Y0, X1, Y1 = 69.57, 184.50, 443.76, 369.55
S = 732.0 / (X1 - X0)
def load(path):
    d = json.load(open(path)); out = []
    for p in d['paths']:
        c = p['color'] or [0, 0, 0]; f = p['fill']
        red = (p['color'] and c[0] > 0.85 and c[1] < 0.1) or (f and f[0] > 0.85 and f[1] < 0.1)
        halo = p['color'] and min(c) > 0.99 and (p['width'] or 0) > 1.5
        if red or halo: continue
        q = dict(p); q['mx0'] = (p['x0'] - X0) * S; q['my0'] = (p['y0'] - Y0) * S; q['mx1'] = (p['x1'] - X0) * S; q['my1'] = (p['y1'] - Y0) * S
        q['cx'] = (q['mx0'] + q['mx1']) / 2; q['cy'] = (q['my0'] + q['my1']) / 2; q['mw'] = p['w'] * S; q['mh'] = p['h'] * S
        q['mpts'] = [[(x - X0) * S, (y - Y0) * S] for x, y in p['pts']]
        out.append(q)
    return out
def g(v): return 'none' if v is None else '%.2f' % (sum(v) / 3)
