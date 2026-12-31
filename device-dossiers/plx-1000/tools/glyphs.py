"""Group the small filled paths of a vector page (outlined legend glyphs) into words and print their mm boxes.
usage: python3 -I tools/glyphs.py <full.json> <x0_pt> <y0_pt> <mm_per_pt> [gap_mm]"""
import sys, json
d = json.load(open(sys.argv[1])); X0, Y0, S = map(float, sys.argv[2:5]); gap = float(sys.argv[5]) if len(sys.argv) > 5 else 1.2
boxes = []
for p in d['paths']:
    if p['fill'] is None: continue
    for s in p['segs']:
        xs = [(q[0] - X0) * S for q in s]; ys = [(q[1] - Y0) * S for q in s]
        b = [min(xs), min(ys), max(xs), max(ys)]
        if b[2] - b[0] < 8 and b[3] - b[1] < 8 and b[0] > -5 and b[2] < 460 and b[1] > -5 and b[3] < 360: boxes.append(b)
groups = []
for b in sorted(boxes):
    for g in groups:
        if b[0] <= g[2] + gap and b[2] >= g[0] - gap and b[1] <= g[3] + 0.3 and b[3] >= g[1] - 0.3:
            g[0] = min(g[0], b[0]); g[1] = min(g[1], b[1]); g[2] = max(g[2], b[2]); g[3] = max(g[3], b[3]); g[4] += 1; break
    else: groups.append(b + [1])
for g in sorted(groups, key=lambda g: (round(g[1]), g[0])):
    print('x %7.2f..%7.2f  y %7.2f..%7.2f  centre (%.2f, %.2f)  h %.2f  n %d' % (g[0], g[2], g[1], g[3], (g[0] + g[2]) / 2, (g[1] + g[3]) / 2, g[3] - g[1], g[4]))
