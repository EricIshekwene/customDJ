"""Shared transform for the manual p5 vector top view (deck mm: origin rear-left of the top face, x right, y toward the DJ)."""
import json, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
X0, Y0, X1, Y1 = 161.142, 147.636, 428.463, 356.386   # body outline path (pt), = the 452.0 / 352.0 dimension extents on p15
W, D = 452.0, 352.0
SX, SY = W / (X1 - X0), D / (Y1 - Y0)                  # 1.69085 and 1.68623 mm/pt (0.27 % apart: published W/D vs drawing)
def mm(x, y): return ((x - X0) * SX, (y - Y0) * SY)
def load(): return json.load(open(os.path.join(HERE, 'work', 'p5.json')))
