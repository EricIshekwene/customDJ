"""List polylines of an elevation (full vector dump) in elevation mm: u = (x_pt - X0)*S, z = (Y0 - y_pt)*S.
usage: python3 -I tools/elev_segs.py <full.json> <X0_pt> <Y0_pt> <S> <umin> <zmin> <umax> <zmax> [min_size]"""
import sys, json, math
a = sys.argv[1:]; d = json.load(open(a[0])); X0, Y0, S = map(float, a[1:4]); ua, za, ub, zb = map(float, a[4:8]); mn = float(a[8]) if len(a) > 8 else 1.0
rows = []
for i, p in enumerate(d['paths']):
    for s in p['segs']:
        us = [(q[0] - X0) * S for q in s]; zs = [(Y0 - q[1]) * S for q in s]
        if min(us) < ua or max(us) > ub or min(zs) < za or max(zs) > zb: continue
        if max(max(us) - min(us), max(zs) - min(zs)) < mn: continue
        rows.append((round(min(zs), 2), round(max(zs), 2), round(min(us), 2), round(max(us), 2), len(s), i, p['fill'] is not None))
rows.sort(key=lambda r: (-r[1], r[2]))
for r in rows: print('z %7.2f..%7.2f  u %7.2f..%7.2f  w %6.2f h %6.2f n %3d path %d fill %s' % (r[0], r[1], r[2], r[3], r[3] - r[2], r[1] - r[0], r[4], r[5], r[6]))
print(len(rows))
