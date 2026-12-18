"""Group concentric closed paths of the page-7 drawing (same centre within tol) and print each group's sizes.
usage: python3 -I clusters.py <p7.json> x0 y0 x1 y1 [min_mm] [max_mm]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meas import *
a = sys.argv[1:]; xa, ya, xb, yb = map(float, a[1:5]); mn = float(a[5]) if len(a) > 5 else 3; mx = float(a[6]) if len(a) > 6 else 60
P = [p for p in load(a[0]) if 'c' in p['types'] and p['mw'] >= mn and p['mh'] >= mn and p['mw'] <= mx and p['mh'] <= mx and xa <= p['cx'] <= xb and ya <= p['cy'] <= yb]
groups = []
for p in sorted(P, key=lambda p: -p['mw'] * p['mh']):
    for gr in groups:
        if abs(gr[0]['cx'] - p['cx']) < 0.35 and abs(gr[0]['cy'] - p['cy']) < 0.35: gr.append(p); break
    else: groups.append([p])
for gr in sorted(groups, key=lambda g: (round(g[0]['cy'] / 4), g[0]['cx'])):
    s = ' '.join('%s%.2fx%.2f' % ('F' if (q['fill'] and min(q['fill']) < 0.5) else ('W' if q['fill'] else ''), q['mw'], q['mh']) for q in gr)
    print('%7.2f %7.2f  %s' % (gr[0]['cx'], gr[0]['cy'], s))
