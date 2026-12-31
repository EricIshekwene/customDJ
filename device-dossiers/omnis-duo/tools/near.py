"""Print drawing features near given points (mm). usage: python3 -I tools/near.py work/features.json x,y[,r] ..."""
import json, sys, math
F = json.load(open(sys.argv[1]))
for a in sys.argv[2:]:
    v = list(map(float, a.split(','))); x, y = v[0], v[1]; r = v[2] if len(v) > 2 else 3
    print('==', x, y)
    seen = set()
    for f in sorted(F, key=lambda f: -(f['w'] * f['d'] + f['w'] + f['d'])):
        key = (f['kind'], f['x'], f['y'], f['w'], f['d'])
        if math.hypot(f['x'] - x, f['y'] - y) <= r and max(f['w'], f['d']) > 0.8 and key not in seen:
            seen.add(key); print('  ', f['kind'], f['x'], f['y'], f['w'], f['d'], f['fill'] or '-', 'S' if f['stroke'] else '', f['types'][:16], f['n'])
