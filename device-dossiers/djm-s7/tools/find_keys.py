"""Find key, pad and opening outlines (line-only closed paths) on the p.9 top drawing and group them by centre.
usage: python3 -I tools/find_keys.py > work/keys.txt   (adapted from djm-s11/tools/find_keys.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
d = load(9); P = d['paths']; items = []
for p in P:
    c = col(p['color'])
    if c in ('#e60013', '#ffffff'): continue
    t = p['types']
    if set(t) - {'l'} or len(t) < 8: continue
    wm, hm = p['w'] * K, p['h'] * K
    if wm < 3 or hm < 3 or wm > 120: continue
    cx, cy = ctr(p); X, Y = mm(cx, cy)
    if Y < -2 or Y > 382: continue
    items.append([X, Y, round(wm, 2), round(hm, 2), len(t), p['i'], col(p['fill']) or '-'])
groups = []
for it in sorted(items, key=lambda r: (round(r[1]), r[0])):
    for g in groups:
        if abs(g[0][0] - it[0]) < 0.8 and abs(g[0][1] - it[1]) < 0.8: g.append(it); break
    else: groups.append([it])
for g in groups:
    g.sort(key=lambda r: -r[2] * r[3]); X = sum(r[0] for r in g) / len(g); Y = sum(r[1] for r in g) / len(g)
    print('x %7.2f y %7.2f  ' % (X, Y) + '  '.join('%.2fx%.2f(%d%s)' % (r[2], r[3], r[4], '' if r[6] == '-' else ' f' + r[6]) for r in g))
print(len(groups), 'groups')
