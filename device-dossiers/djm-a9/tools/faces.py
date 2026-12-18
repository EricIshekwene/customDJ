"""Front and rear drawings (manual DRI1785B p.10) in face mm: u from the viewer's left, z up from the desk.
usage: python3 -I tools/faces.py front|rear [u0 z0 u1 z1 minsize]
Scale: top-plate width 419.546 pt = 407.4 mm (k = 0.971050); z from the feet bottom line."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vec import load
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P, S = load(os.path.join(HERE, 'raw/manuals/DJM-A9_DRI1785B_manual_en.pdf'), 10)
K = 407.4 / (465.003 - 45.457); X0 = 45.457
which = sys.argv[1]; BASE = 248.754 if which == 'front' else None
if which == 'rear':
    b = [p for p in P if abs(p['bbox'][1] - 346.687) < 0.01 and p['fill']][0]; BASE = b['bbox'][3]
    X0 = b['bbox'][0]
Y0, Y1 = (100, 250) if which == 'front' else (340, 495)
args = list(map(float, sys.argv[2:])) if len(sys.argv) > 2 else [-10, -10, 420, 200, 2]
out = []
for p in P:
    if p['annot']: continue
    x0, y0, x1, y1 = p['bbox']
    if not (Y0 < y0 < Y1): continue
    u = ((x0 + x1) / 2 - X0) * K; z = (BASE - (y0 + y1) / 2) * K; w = (x1 - x0) * K; h = (y1 - y0) * K
    if args[0] <= u <= args[2] and args[1] <= z <= args[3] and max(w, h) >= args[4]:
        t = p['types']; circ = t.count('c') >= 4 and t.count('l') == 0 and abs(w - h) < 0.08 * max(w, h)
        out.append((round(z, 2), round(u, 2), round(w, 2), round(h, 2), 'CIRCLE' if circ else t[:12], p['fill'] and [round(c, 2) for c in p['fill']]))
for o in sorted(out, key=lambda o: (-o[0], o[1])): print(f'u {o[1]:7.2f} z {o[0]:6.2f}  w {o[2]:6.2f} h {o[3]:6.2f}  {o[4]} {o[5]}')
print('scale', K, 'base', BASE, 'x0', X0)
