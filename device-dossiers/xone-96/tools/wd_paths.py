"""List top-view paths inside a mm box, with their mm bbox. usage: python3 -I tools/wd_paths.py x0 y0 x1 y1 [minsize_mm]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
x0, y0, x1, y1 = map(float, sys.argv[1:5]); ms = float(sys.argv[5]) if len(sys.argv) > 5 else 0
d = load()
for p in top_paths(d):
    a = mm(p['x0'], p['y0']); b = mm(p['x1'], p['y1'])
    if a[0] >= x0 and b[0] <= x1 and a[1] >= y0 and b[1] <= y1 and max(b[0] - a[0], b[1] - a[1]) >= ms:
        print(f"{a[0]:7.2f} {a[1]:7.2f} {b[0]:7.2f} {b[1]:7.2f}  w{b[0]-a[0]:6.2f} h{b[1]-a[1]:6.2f} {p['types'][:16]:16s} fill={p['fill']} lw={p['width']}")
