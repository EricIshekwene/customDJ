"""Group circle features (work/features.json, mm) by centre and list their diameters. usage: circles.py work/features.json [min_dia] [box x0,y0,x1,y1]"""
import json, sys, math
F = json.load(open(sys.argv[1])); mn = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
box = list(map(float, sys.argv[3].split(','))) if len(sys.argv) > 3 else None
cs = [f for f in F if f['kind'] == 'circle' and f['w'] >= mn]
if box: cs = [f for f in cs if box[0] <= f['x'] <= box[2] and box[1] <= f['y'] <= box[3]]
groups = []
for f in sorted(cs, key=lambda f: -f['w']):
    for g in groups:
        if math.hypot(g[0]['x'] - f['x'], g[0]['y'] - f['y']) < 0.6: g.append(f); break
    else: groups.append([f])
for g in sorted(groups, key=lambda g: (round(g[0]['y'] / 4), g[0]['x'])):
    print(f"{g[0]['x']:7.2f} {g[0]['y']:7.2f}  " + ' '.join(f"{f['w']:.2f}{'F' if f['fill'] == 'dark' else ('w' if f['fill'] == 'light' else ('m' if f['fill'] else 's'))}" for f in g))
