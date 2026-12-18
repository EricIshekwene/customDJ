"""Precise centre and size (mm) of the paths nearest given approximate centres and sizes on a vector page.
usage: python3 -I tools/measure/pick.py work/p12.json X0 Y0 S 'name:cx,cy,w,h' ...   (w,h approximate, mm)"""
import json, sys
a = sys.argv[1:]; d = json.load(open(a[0])); X0, Y0, S = map(float, a[1:4])
P = []
for p in d['paths']:
    x0, y0, x1, y1 = (p['x0'] - X0) * S, (p['y0'] - Y0) * S, (p['x1'] - X0) * S, (p['y1'] - Y0) * S
    lw = (p['width'] or 0) * S
    P.append(((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, lw, p, (x0, y0, x1, y1)))
for q in a[4:]:
    nm, v = q.split(':'); cx, cy, w, h = map(float, v.split(','))
    best = min(P, key=lambda r: abs(r[0] - cx) + abs(r[1] - cy) + abs(r[2] - w) + abs(r[3] - h))
    x, y, ww, hh, lw, p, bb = best
    print(f'{nm:14s} c=({x:.3f},{y:.3f}) w={ww:.3f} h={hh:.3f} (centre-line {ww - lw:.3f} x {hh - lw:.3f}) bbox=({bb[0]:.3f},{bb[1]:.3f},{bb[2]:.3f},{bb[3]:.3f}) {p["types"][:10]}')
