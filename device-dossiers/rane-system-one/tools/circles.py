"""List round sub-paths (circles and rings) clustered by centre, from subpaths.py output.
usage: python3 -I circles.py <sub.json> [min_dia_mm] [max_dia_mm] [x0,y0,x1,y1 mm window]"""
import sys, json
S = json.load(open(sys.argv[1])); mn = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0; mx = float(sys.argv[3]) if len(sys.argv) > 3 else 999
win = [float(v) for v in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
cl = []
for s in S:
    if s['nc'] < 4 or abs(s['w'] - s['d']) > 0.25 or not (mn <= s['w'] <= mx): continue
    if win and not (win[0] <= s['cx'] <= win[2] and win[1] <= s['cy'] <= win[3]): continue
    for c in cl:
        if abs(c['x'] - s['cx']) < 0.3 and abs(c['y'] - s['cy']) < 0.3: c['d'].append((s['w'], s['fill'])); break
    else: cl.append({'x': s['cx'], 'y': s['cy'], 'd': [(s['w'], s['fill'])]})
for c in sorted(cl, key=lambda c: (round(c['y'] / 5), c['x'])):
    ds = sorted(set((round(a, 2), b) for a, b in c['d']), reverse=True)
    print('%7.2f %7.2f  n=%-3d %s' % (c['x'], c['y'], len(c['d']), ' '.join('%s%s' % (a, '' if b == 0 else '/%s' % b) for a, b in ds[:8])))
print(len(cl), 'clusters')
