"""List the drawing's circles, rectangles and enclosed regions near given points (panel mm).
usage: python3 -I tools/near.py <shapes.json> <blobs.json> x,y[,radius] [x,y ...]"""
import sys, json
s = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2]))
for q in sys.argv[3:]:
    v = list(map(float, q.split(','))); x, y = v[0], v[1]; rad = v[2] if len(v) > 2 else 4.0
    print(f'== near {x},{y} (r {rad})')
    for c in s['circles']:
        if abs(c['x'] - x) < rad and abs(c['y'] - y) < rad and not (21.3 < c['dia'] < 21.9): print('  circle', c['x'], c['y'], 'dia', c['dia'])
    for r in s['rects']:
        if abs(r['x'] - x) < rad and abs(r['y'] - y) < rad and r['w'] > 1.5 and r['d'] > 1.5: print('  rect  ', r['x'], r['y'], f"{r['w']}x{r['d']}", 'r', r['r'], r['types'])
    for r in B:
        if abs(r['x'] - x) < rad and abs(r['y'] - y) < rad and r['w'] > 1.5 and r['d'] > 1.5: print('  region', r['x'], r['y'], f"{r['w']}x{r['d']}", 'fill', r['fill'])
