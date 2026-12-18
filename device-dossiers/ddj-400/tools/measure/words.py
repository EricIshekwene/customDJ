"""Cluster small glyph paths (filled, < 6 mm) of the p.5 drawing into words/legends. usage: words.py <p5_mm.json> x0 y0 x1 y1
Prints each cluster: centre, bbox, height (cap height ~ legend size), glyph count, fill colour (D dark legend on light, W white legend on dark box)."""
import sys, json
d = json.load(open(sys.argv[1])); X0, Y0, X1, Y1 = map(float, sys.argv[2:6])
g = [e for e in d['paths'] if e['fill'] in ('D', 'W') and max(e['w'], e['h']) < 6 and e['stroke'] is None and X0 <= e['cx'] <= X1 and Y0 <= e['cy'] <= Y1 and e['types'] != 'llc' and e['types'] != 're']
g.sort(key=lambda e: (round(e['cy']), e['cx']))
clusters = []
for e in g:
    for c in clusters:
        if c['fill'] == e['fill'] and abs((c['y0'] + c['y1']) / 2 - e['cy']) < 1.2 and e['x0'] - c['x1'] < 1.1 and c['x0'] - e['x1'] < 1.1:
            c['x0'] = min(c['x0'], e['x0']); c['x1'] = max(c['x1'], e['x1']); c['y0'] = min(c['y0'], e['y0']); c['y1'] = max(c['y1'], e['y1']); c['n'] += 1; break
    else:
        clusters.append({'x0': e['x0'], 'x1': e['x1'], 'y0': e['y0'], 'y1': e['y1'], 'n': 1, 'fill': e['fill']})
# merge pass
changed = True
while changed:
    changed = False
    for i in range(len(clusters)):
        for j in range(i + 1, len(clusters)):
            a, b = clusters[i], clusters[j]
            if a['fill'] == b['fill'] and abs((a['y0'] + a['y1']) / 2 - (b['y0'] + b['y1']) / 2) < 1.2 and b['x0'] - a['x1'] < 1.1 and a['x0'] - b['x1'] < 1.1:
                a['x0'] = min(a['x0'], b['x0']); a['x1'] = max(a['x1'], b['x1']); a['y0'] = min(a['y0'], b['y0']); a['y1'] = max(a['y1'], b['y1']); a['n'] += b['n']; clusters.pop(j); changed = True; break
        if changed: break
for c in sorted(clusters, key=lambda c: (round(c['y0']), c['x0'])):
    print(f"c=({(c['x0']+c['x1'])/2:7.2f},{(c['y0']+c['y1'])/2:7.2f}) w={c['x1']-c['x0']:6.2f} h={c['y1']-c['y0']:5.2f} n={c['n']:2d} {c['fill']}")
