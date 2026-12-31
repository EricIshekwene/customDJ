"""Group the drawing's glyph outlines (legends are paths, not text) into text lines, in panel mm.
usage: python3 -I glyphs.py <p9.json> [x0 x1 y0 y1]   -> cx cy w h nglyphs (h ~ cap height)"""
import json, sys
D = json.load(open(sys.argv[1])); X0, Y0 = 80.616, 175.011; S = 711.4 / 354.66
box = list(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else [-99, 999, -99, 999]
G = []
for r in D['paths']:
    if not (r['y0'] > 165 and r['y1'] < 370 and r['x0'] > 70 and r['x1'] < 445): continue
    if r['fill'] is None or r['color'] is not None: continue
    if r['fill'][0] > 0.5: continue
    w, h = r['w'] * S, r['h'] * S
    if w > 4.5 or h > 3.7 or h < 0.9: continue
    G.append([(r['x0'] - X0) * S, (r['y0'] - Y0) * S, (r['x1'] - X0) * S, (r['y1'] - Y0) * S])
G.sort(key=lambda g: (g[1], g[0]))
lines = []
for g in G:
    for L in lines:
        if abs((L[1] + L[3]) / 2 - (g[1] + g[3]) / 2) < 0.9 and g[0] - L[2] < 1.6 and L[0] - g[2] < 1.6:
            L[0] = min(L[0], g[0]); L[1] = min(L[1], g[1]); L[2] = max(L[2], g[2]); L[3] = max(L[3], g[3]); L[4] += 1; break
    else: lines.append(g + [1])
# merge again (chains)
changed = True
while changed:
    changed = False
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            a, b = lines[i], lines[j]
            if abs((a[1] + a[3]) / 2 - (b[1] + b[3]) / 2) < 0.9 and b[0] - a[2] < 1.6 and a[0] - b[2] < 1.6:
                a[0] = min(a[0], b[0]); a[1] = min(a[1], b[1]); a[2] = max(a[2], b[2]); a[3] = max(a[3], b[3]); a[4] += b[4]; lines.pop(j); changed = True; break
        if changed: break
for L in sorted(lines, key=lambda L: (round(L[1] / 3), L[0])):
    cx, cy = (L[0] + L[2]) / 2, (L[1] + L[3]) / 2
    if box[0] <= cx <= box[1] and box[2] <= cy <= box[3]:
        print('%7.2f %7.2f  w %5.2f h %4.2f  n %d' % (cx, cy, L[2] - L[0], L[3] - L[1], L[4]))
