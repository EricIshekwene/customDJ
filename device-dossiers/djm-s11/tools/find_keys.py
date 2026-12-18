"""Find the chamfered key outlines on the p.10 top drawing and group them by centre (hole, cap, face).
usage: python3 -I tools/find_keys.py > work/keys.txt"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
d = load(10); P = d['paths']; items = []
for p in P:
    if p['i'] < 27 or is_red(p) or is_halo(p): continue
    t = p['types']
    if set(t) != {'l'} or len(t) not in (19, 24): continue
    wm, hm = p['w'] * K, p['h'] * K
    if wm < 4 or hm < 4: continue
    cx, cy = ctr(p); X, Y = mm(cx, cy); items.append([X, Y, round(wm, 2), round(hm, 2), len(t), p['i']])
groups = []
for it in sorted(items, key=lambda r: (round(r[1]), r[0])):
    for g in groups:
        if abs(g[0][0] - it[0]) < 0.8 and abs(g[0][1] - it[1]) < 0.8: g.append(it); break
    else: groups.append([it])
for g in groups:
    g.sort(key=lambda r: -r[2] * r[3]); X = sum(r[0] for r in g) / len(g); Y = sum(r[1] for r in g) / len(g)
    print('x %7.2f y %7.2f  ' % (X, Y) + '  '.join('%.2fx%.2f(%d)' % (r[2], r[3], r[4]) for r in g))
print(len(groups), 'groups')
