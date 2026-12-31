"""Shared constants for reading the quick start p.3 vector top drawing (DRH1667A)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
X0, Y0, X1, Y1 = 451.034, 470.735, 905.777, 687.428          # outer edge of the drawn body outline (pt)
K = 526.0 / (X1 - X0)                                          # mm per pt, from the published 526.0 mm width
def load():
    d = json.load(open(os.path.join(ROOT, 'work', 'qs_p3.json')))
    return [p for p in d['paths'] if X0 - 15 < p['x0'] < X1 + 15 and Y0 - 15 < p['y0'] < Y1 + 15 and p['x1'] < X1 + 15 and p['y1'] < Y1 + 15]
def mm(xpt, ypt): return ((xpt - X0) * K, (ypt - Y0) * K)
def box_mm(p):
    a = mm(p['x0'], p['y0']); b = mm(p['x1'], p['y1']); return a[0], a[1], b[0], b[1]
