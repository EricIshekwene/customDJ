"""Rebuild rectangles (keys, pads, openings, print boxes) on the p.9 top drawing from single straight segments:
two horizontal segments of the same length and centre x plus two vertical segments of the same length and centre y,
meeting within a corner gap (rounded or chamfered corners are separate paths). Groups nested rectangles by centre.
usage: python3 -I tools/find_rects.py > work/rects.txt"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
d = load(9); H, V = [], []
for p in d['paths']:
    if col(p['color']) in ('#e60013', '#ffffff'): continue
    if p['types'] != 'l': continue
    (ax, ay), (bx, by) = p['pts'][0], p['pts'][-1]
    a = mm(ax, ay); b = mm(bx, by)
    if abs(a[1] - b[1]) < 0.02 and abs(a[0] - b[0]) > 1.0: H.append((min(a[0], b[0]), max(a[0], b[0]), (a[1] + b[1]) / 2))
    elif abs(a[0] - b[0]) < 0.02 and abs(a[1] - b[1]) > 1.0: V.append((min(a[1], b[1]), max(a[1], b[1]), (a[0] + b[0]) / 2))
rects = []
for i, h1 in enumerate(H):
    for h2 in H[i + 1:]:
        if abs(h1[0] - h2[0]) > 0.06 or abs(h1[1] - h2[1]) > 0.06 or abs(h1[2] - h2[2]) < 1.0: continue
        top, bot = min(h1[2], h2[2]), max(h1[2], h2[2]); x0, x1 = h1[0], h1[1]
        L = [v for v in V if x0 - 3.0 < v[2] <= x0 + 0.02 and top - 0.02 <= v[0] < top + 3.0 and bot - 3.0 < v[1] <= bot + 0.02]
        R = [v for v in V if x1 - 0.02 <= v[2] < x1 + 3.0 and top - 0.02 <= v[0] < top + 3.0 and bot - 3.0 < v[1] <= bot + 0.02]
        for l in L:
            for r in R:
                if abs(l[0] - r[0]) < 0.06 and abs(l[1] - r[1]) < 0.06 and abs((x0 - l[2]) - (r[2] - x1)) < 0.08 and abs((l[0] - top) - (bot - l[1])) < 0.08:
                    rects.append((round(l[2], 2), round(top, 2), round(r[2], 2), round(bot, 2), round(x0 - l[2], 2)))
rects = sorted(set(rects))
groups = []
for r in sorted(rects, key=lambda r: (round((r[1] + r[3]) / 2), r[0])):
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    for g in groups:
        if abs(g[0][0] - cx) < 0.8 and abs(g[0][1] - cy) < 0.8: g[1].append(r); break
    else: groups.append([(cx, cy), [r]])
for (cx, cy), rs in groups:
    rs.sort(key=lambda r: -(r[2] - r[0]) * (r[3] - r[1]))
    print('x %7.2f y %7.2f  ' % (sum((r[0] + r[2]) / 2 for r in rs) / len(rs), sum((r[1] + r[3]) / 2 for r in rs) / len(rs)) +
          '  '.join('%.2fx%.2f(c%.2f)' % (r[2] - r[0], r[3] - r[1], r[4]) for r in rs))
print(len(groups), 'groups', len(H), 'H', len(V), 'V')
