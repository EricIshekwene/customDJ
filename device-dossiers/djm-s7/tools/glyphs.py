"""Cluster the filled glyph paths of the p.9 top drawing into text lines (legend boxes in mm).
usage: python3 -I tools/glyphs.py > work/glyph_lines.txt"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
d = load(9); G = []
for p in d['paths']:
    f = col(p['fill'])
    if f not in ('#231916', '#060304', '#020202', '#000000') or p['color'] is not None: continue
    w, h = p['w'] * K, p['h'] * K
    if not (0.15 < h < 3.6 and w < 6.0): continue
    a = mm(p['x0'], p['y0']); b = mm(p['x1'], p['y1'])
    if a[1] < -1 or b[1] > 380: continue
    G.append([a[0], a[1], b[0], b[1]])
G.sort(key=lambda r: (round((r[1] + r[3]) / 2 / 1.0), r[0]))
lines = []
for g in G:
    cy, hh = (g[1] + g[3]) / 2, g[3] - g[1]
    for L in lines:
        lcy = (L[1] + L[3]) / 2; lh = L[3] - L[1]
        if abs(cy - lcy) < 0.45 * max(hh, lh, 1.2) and g[0] - L[2] < 1.6 * max(lh, 1.0) and L[0] - g[2] < 1.6 * max(lh, 1.0):
            L[0] = min(L[0], g[0]); L[1] = min(L[1], g[1]); L[2] = max(L[2], g[2]); L[3] = max(L[3], g[3]); L[4] += 1; break
    else: lines.append(g + [1])
for L in sorted(lines, key=lambda r: (round(r[1]), r[0])):
    if L[4] < 2 and (L[2] - L[0]) < 1.2: continue
    print('cx %7.2f cy %7.2f  w %5.2f h %4.2f  n %2d   rect %.2f %.2f %.2f %.2f' % ((L[0] + L[2]) / 2, (L[1] + L[3]) / 2, L[2] - L[0], L[3] - L[1], L[4], *L[:4]))
