"""Print drawing features inside a box or near a point (mm). usage: near.py work/features.json x,y,r | x0,y0,x1,y1:box ..."""
import json, sys, math
F = json.load(open(sys.argv[1]))
for a in sys.argv[2:]:
    if a.endswith(':box'):
        x0, y0, x1, y1 = map(float, a[:-4].split(',')); sel = [f for f in F if x0 <= f['x'] <= x1 and y0 <= f['y'] <= y1]
    else:
        v = list(map(float, a.split(','))); x, y = v[0], v[1]; r = v[2] if len(v) > 2 else 3; sel = [f for f in F if math.hypot(f['x'] - x, f['y'] - y) <= r]
    print('==', a)
    for f in sorted(sel, key=lambda f: (round(f['y']), f['x'])):
        if max(f['w'], f['d']) > 0.8:
            print(f"  {f['kind']:6s} c=({f['x']:7.2f},{f['y']:7.2f}) [{f['x0']:7.2f},{f['y0']:7.2f} .. {f['x1']:7.2f},{f['y1']:7.2f}] {f['w']:6.2f}x{f['d']:6.2f} {f['fill'] or '-':5s} {'S' if f['stroke'] else ' '} lw={f['lw']} {f['types'][:16]} n={f['n']} #{f['i']}")
