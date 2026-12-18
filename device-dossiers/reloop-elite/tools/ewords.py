"""Group glyph paths of the p.15 elevations into words, in unit mm (front: x, z; rear: x_rear_view, z).
usage: python3 -I tools/ewords.py <front|rear> [hmax_mm]"""
import sys, json, os
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = 290.0 / 467.433; XM = (61.671 + 519.432) / 2
which = sys.argv[1]; HMAX = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
BASE = 239.56 if which == 'front' else 451.03
d = json.load(open(os.path.join(DEV, 'work/v15.json')))
g = []
for p in d['paths']:
    if not p['fill'] or p['color']: continue
    x0, x1 = (p['x0'] - XM) * K + 145, (p['x1'] - XM) * K + 145; z0, z1 = (BASE - p['y1']) * K, (BASE - p['y0']) * K
    if z1 < -2 or z0 > 112 or x0 < -5 or x1 > 295: continue
    if z1 - z0 > HMAX or x1 - x0 > 6 or z1 - z0 < 0.6: continue
    g.append([x0, z0, x1, z1, round(p['fill'][0], 2)])
g.sort(key=lambda b: (round(b[1]), b[0])); words = []
for b in g:
    for w in words:
        if abs(w[1] - b[1]) < 0.6 and abs(w[3] - b[3]) < 0.8 and b[0] - w[2] < 1.0 and w[0] - b[2] < 1.0 and w[4] == b[4]:
            w[0] = min(w[0], b[0]); w[2] = max(w[2], b[2]); w[1] = min(w[1], b[1]); w[3] = max(w[3], b[3]); w[5] += 1; break
    else: words.append(b[:5] + [1])
for w in sorted(words, key=lambda w: (-w[3], w[0])):
    print('x %6.2f..%6.2f c %6.2f  z %5.2f..%5.2f c %5.2f  h %4.2f n %2d fill %s' % (w[0], w[2], (w[0] + w[2]) / 2, w[1], w[3], (w[1] + w[3]) / 2, w[3] - w[1], w[5], w[4]))
