"""Shared helpers for measuring the DJM-S5 manual drawings (DRI1776A p.8 top, p.9 front, p.10 rear).
Top: scale K mm/pt from the published 245 mm width = drawn body outline (path 338) 207.256 pt; origin at the rear-left
corner of the top face (x0 162.074 pt, y0 168.829 pt)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); DEV = os.path.dirname(HERE)
X0, Y0, X1, Y1 = 162.074, 168.829, 369.33, 464.066
K = 245.0 / (X1 - X0)

def load(page):
    return json.load(open(os.path.join(DEV, 'work', 'v%d.json' % page)))

def mm(x, y):
    return round((x - X0) * K, 2), round((y - Y0) * K, 2)

def is_red(p):
    c = p.get('color')
    return c is not None and c[0] > 0.85 and c[1] < 0.05

def is_halo(p):
    c = p.get('color')
    return c is not None and c == [1.0, 1.0, 1.0] and (p.get('width') or 0) >= 1.9

def ctr(p):
    return (p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2

def col(c):
    return None if c is None else '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c)
