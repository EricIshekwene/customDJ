"""Shared helpers for reading the DDJ-REV5 manual (DRI1872B) page 7 top drawing (vector) in mm.
Frame: outer body outline x 73.704..447.896 pt, y 176.773..360.815 pt (rear-left outer corner = origin).
Scale: published max width 736 mm / 374.192 pt = 1.966905 mm per pt (tag drw). Checks: the top-face plate outline
is then 720.0 x 352.0 mm and the body 736.0 x 362.0 mm; front knobs to rear parts 377.3 mm (published 377.2).
usage as a module: from meas import load, S, X0, Y0, mm"""
import json
X0, Y0, X1, Y1 = 73.704, 176.773, 447.896, 360.815
S = 736.0 / (X1 - X0)
def mm(xpt, ypt): return ((xpt - X0) * S, (ypt - Y0) * S)
def is_red(p):
    c = p.get('color'); f = p.get('fill')
    return bool((c and c[0] > 0.85 and c[1] < 0.2 and c[2] < 0.25) or (f and f[0] > 0.85 and f[1] < 0.2 and f[2] < 0.25))
def load(path, keep_red=False):
    d = json.load(open(path)); out = []
    for p in d['paths']:
        if not keep_red and is_red(p): continue
        c = p.get('color')
        if c and min(c) > 0.99 and (p.get('width') or 0) > 1.5 and not p.get('fill'): continue  # white halo strokes under callouts
        q = dict(p)
        q['mx0'], q['my0'] = mm(p['x0'], p['y0']); q['mx1'], q['my1'] = mm(p['x1'], p['y1'])
        q['cx'] = (q['mx0'] + q['mx1']) / 2; q['cy'] = (q['my0'] + q['my1']) / 2; q['mw'] = p['w'] * S; q['mh'] = p['h'] * S
        q['mpts'] = [list(mm(x, y)) for x, y in p['pts']]
        out.append(q)
    return out
def texts(path):
    d = json.load(open(path)); out = []
    for t in d['text']:
        b = t['bbox']; x0, y0 = mm(b[0], b[1]); x1, y1 = mm(b[2], b[3]); out.append({'text': t['text'], 'box': [x0, y0, x1, y1], 'size_mm': t['size'] * S})
    return out
def g(v): return 'none' if v is None else '%.2f' % (sum(v) / 3)
