"""Cluster the small filled glyph paths of the qs3 drawing into words (bounding boxes in panel mm)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qs3


def words(gap=1.1):
    sh = qs3.shapes()
    g = [s for s in sh if s['fill'] == 0.7 and s['stroke'] is None and max(s['w'], s['d']) < 4.2 and not (s['circle'] and s['w'] > 1.0)
         and not (s['types'] == 're' and (s['w'] > 3 or s['d'] > 3))]
    g.sort(key=lambda s: s['x0'])
    clusters = []
    for s in g:
        for c in clusters:
            if s['x0'] - c['x1'] < gap and min(c['y1'], s['y1']) - max(c['y0'], s['y0']) > -0.3 and abs((s['y0'] + s['y1']) / 2 - (c['y0'] + c['y1']) / 2) < 1.6:
                c['x0'] = min(c['x0'], s['x0']); c['x1'] = max(c['x1'], s['x1']); c['y0'] = min(c['y0'], s['y0']); c['y1'] = max(c['y1'], s['y1']); c['n'] += 1
                break
        else:
            clusters.append(dict(x0=s['x0'], x1=s['x1'], y0=s['y0'], y1=s['y1'], n=1))
    return clusters


if __name__ == '__main__':
    W = words()
    W.sort(key=lambda c: (round(c['y0'] / 2.5), c['x0']))
    for c in W:
        print(f"{(c['x0']+c['x1'])/2:7.2f} {(c['y0']+c['y1'])/2:7.2f}  w{c['x1']-c['x0']:6.2f} h{c['y1']-c['y0']:5.2f} n{c['n']}")
