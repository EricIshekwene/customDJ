"""Shared helpers for measuring the DJM-S11 manual drawings (p.10 top, p.11 front, p.12 rear).
Top: scale K mm/pt from the published 267 mm width = drawn body outline 184.26 pt; origin at the rear-left corner of the
top face (x0 161.497 pt, y0 175.624 pt)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); DEV = os.path.dirname(HERE)
X0, Y0, X1, Y1 = 161.497, 175.624, 345.757, 468.176
K = 267.0 / (X1 - X0)
RED = (0.9, 0.0, 0.07)

def load(page):
    return json.load(open(os.path.join(DEV, 'work', 'v%d.json' % page)))

def mm(x, y):
    return round((x - X0) * K, 2), round((y - Y0) * K, 2)

def is_red(p):
    c = p.get('color')
    return c is not None and abs(c[0] - 0.9) < 0.02 and c[1] < 0.05

def is_halo(p):
    c = p.get('color')
    return c is not None and c == [1.0, 1.0, 1.0] and (p.get('width') or 0) >= 1.9

def ctr(p):
    return (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2

def rect_mm(p):
    a = mm(p['x0'], p['y0']); b = mm(p['x1'], p['y1'])
    return [a[0], a[1], b[0], b[1]]

def col(c):
    return None if c is None else '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)
