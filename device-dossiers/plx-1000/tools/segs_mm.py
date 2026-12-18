"""List the polylines of a full vector dump inside a panel-mm window, with their mm bbox (for reading keys, frames, slots).
usage: python3 -I tools/segs_mm.py <full.json> <x0_pt> <y0_pt> <mm_per_pt> <xmin> <ymin> <xmax> <ymax> [min_size_mm] [--closed]"""
import sys, json, math
a = sys.argv[1:]; d = json.load(open(a[0])); X0, Y0, S = map(float, a[1:4]); xa, ya, xb, yb = map(float, a[4:8]); mn = float(a[8]) if len(a) > 8 and not a[8].startswith('--') else 1.0
closed_only = '--closed' in a
rows = []
for i, p in enumerate(d['paths']):
    for j, s in enumerate(p['segs']):
        xs = [(q[0] - X0) * S for q in s]; ys = [(q[1] - Y0) * S for q in s]
        bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
        if bx0 < xa or bx1 > xb or by0 < ya or by1 > yb: continue
        if max(bx1 - bx0, by1 - by0) < mn: continue
        cl = math.hypot(xs[0] - xs[-1], ys[0] - ys[-1]) < 0.05
        if closed_only and not cl: continue
        rows.append((round(bx0, 2), round(by0, 2), round(bx1, 2), round(by1, 2), round(bx1 - bx0, 2), round(by1 - by0, 2), len(s), cl, i, j, p['width'], p['fill'] is not None))
rows.sort(key=lambda r: (r[1], r[0]))
for r in rows: print('x %7.2f..%7.2f  y %7.2f..%7.2f  w %6.2f d %6.2f  n %4d closed %s  path %d seg %d lw %s fill %s' % (r[0], r[2], r[1], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], r[11]))
print(len(rows), 'polylines')
