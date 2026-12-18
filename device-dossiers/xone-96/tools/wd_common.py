"""Shared helpers for reading the Xone:96 weights-and-dims vector drawing (raw/manuals/XONE_96-WEIGHTS-AND-DIMS.pdf p1).
Top view outline in pt: x 187.56..425.70 (= 336.00 mm), y 233.96..510.44 (= 390.00 mm dimension).
Scale: 336 / 238.14 = 1.410935 mm per pt (the sheet is drawn at 1:4; 1:4 would be 1.411111)."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
X0, Y0, X1, Y1 = 187.56, 233.96, 425.70, 510.44
K = 336.0 / (X1 - X0)
def mm(x, y): return ((x - X0) * K, (y - Y0) * K)
def load(): return json.load(open(os.path.join(ROOT, 'work', 'wd.json')))
def top_paths(d):
    return [p for p in d['paths'] if p['x0'] >= X0 - 1 and p['x1'] <= X1 + 1 and p['y0'] >= Y0 - 1 and p['y1'] <= Y1 + 1]
