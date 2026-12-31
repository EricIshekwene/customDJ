"""Group the outlined legend glyphs on the top-panel page into text boxes (mm). Glyphs are small dark-filled paths;
neighbours on one line (gap under 1.1 mm, same height band) are merged.
usage: python3 -I glyphs.py <rings.json> > boxes.txt"""
import sys, json
d = json.load(open(sys.argv[1])); G = []
for p in d['paths']:
    c = p['contours']
    if not c or p['fill'] != 'D': continue
    x0 = min(q[0] for q in c); y0 = min(q[1] for q in c); x1 = max(q[2] for q in c); y1 = max(q[3] for q in c)
    if 0.6 < y1 - y0 < 4.2 and x1 - x0 < 4.0 and ('c' in p['types'] or len(p['types']) > 4): G.append([x0, y0, x1, y1])
G.sort(key=lambda b: (round((b[1] + b[3]) / 2), b[0])); boxes = []
for g in G:
    for b in boxes:
        if abs((g[1] + g[3]) / 2 - (b[1] + b[3]) / 2) < 0.9 and g[0] - b[2] < 1.1 and b[0] - g[2] < 1.1:
            b[0] = min(b[0], g[0]); b[1] = min(b[1], g[1]); b[2] = max(b[2], g[2]); b[3] = max(b[3], g[3]); b[4] += 1; break
    else: boxes.append(g + [1])
for b in sorted(boxes, key=lambda b: (b[1], b[0])):
    if b[4] >= 1: print('x %6.1f..%6.1f  y %6.1f..%6.1f  c=(%6.1f,%6.1f) h=%.2f n=%d' % (b[0], b[2], b[1], b[3], (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, b[3] - b[1], b[4]))
