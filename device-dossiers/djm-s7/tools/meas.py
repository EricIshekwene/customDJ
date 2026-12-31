"""Shared helpers for measuring the DJM-S7 manual drawings (DRI1682B p.9 top, p.10 front, p.11 rear).
Top: scale K mm/pt from the published 267 mm width = drawn top-face outline 207.284 pt (x 162.636-369.920 pt);
origin at the rear-left corner of the top face (x0 162.636 pt, y0 169.656 pt); front edge y 463.848 pt."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); DEV = os.path.dirname(HERE)
X0, Y0, X1, Y1 = 162.636, 169.656, 369.920, 463.848
K = 267.0 / (X1 - X0)

def load(page):
    return json.load(open(os.path.join(DEV, 'work', 'v%d.json' % page)))

def mm(x, y):
    return round((x - X0) * K, 2), round((y - Y0) * K, 2)

def ctr(p):
    return (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2

def rect_mm(p):
    a = mm(p['x0'], p['y0']); b = mm(p['x1'], p['y1'])
    return [a[0], a[1], b[0], b[1]]

def col(c):
    return None if c is None else '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)
