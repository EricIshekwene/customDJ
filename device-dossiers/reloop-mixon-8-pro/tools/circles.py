"""List concentric circle groups in the firmware-PDF vector drawing, in unit mm.
usage: python3 -I circles.py <fw_p1.json>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import to_mm, S
d = json.load(open(sys.argv[1]))
P = [p for p in d['paths'] if p['w'] < 500]
circ = [p for p in P if p['types'].startswith('cccc') and len(p['types']) <= 5 and abs(p['w'] - p['h']) < 0.15 and p['w'] > 0.5]
cl = []
for p in circ:
    cx, cy = to_mm((p['x0'] + p['x1']) / 2, (p['y0'] + p['y1']) / 2)
    dia = p['w'] * S
    for c in cl:
        if abs(c['cx'] - cx) < 0.5 and abs(c['cy'] - cy) < 0.5:
            c['d'].append(dia); c['fill'] |= p['fill'] is not None; break
    else:
        cl.append(dict(cx=cx, cy=cy, d=[dia], fill=p['fill'] is not None))
for c in sorted(cl, key=lambda c: (round(c['cy'] / 4), c['cx'])):
    ds = sorted(set(round(x, 1) for x in c['d']), reverse=True)
    print(f"{c['cx']:7.2f} {c['cy']:7.2f}  {ds[:10]} {'F' if c['fill'] else ''}")
