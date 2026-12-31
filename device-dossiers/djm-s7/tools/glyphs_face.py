"""Cluster filled glyph paths of the front (p.10) or rear (p.11) elevation into text lines, in mm (x from the viewer's left,
z up from the desk; outline path 3 = 267 mm).  usage: python3 -I tools/glyphs_face.py <10|11>"""
import sys, os, json
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pg = int(sys.argv[1]); v = json.load(open(os.path.join(DEV, 'work', 'v%d.json' % pg))); o = v['paths'][3]
k = 267.0 / o['w']; ox, ob = o['x0'], o['y1']
def col(c): return None if c is None else '#%02x%02x%02x' % tuple(int(round(t * 255)) for t in c[:3])
G = []
for p in v['paths']:
    if p['fill'] is None or p['color'] is not None: continue
    w, h = p['w'] * k, p['h'] * k
    if not (0.15 < h < 3.6 and w < 6.0): continue
    x0, x1 = (p['x0'] - ox) * k, (p['x1'] - ox) * k; z0, z1 = (ob - p['y1']) * k, (ob - p['y0']) * k
    if x0 < -1 or x1 > 268 or z0 < 0 or z1 > 110: continue
    G.append([x0, z0, x1, z1, col(p['fill'])])
lines = []
for g in sorted(G, key=lambda r: (round((r[1] + r[3]) / 2), r[0])):
    cz, hh = (g[1] + g[3]) / 2, g[3] - g[1]
    for L in lines:
        lcz = (L[1] + L[3]) / 2; lh = L[3] - L[1]
        if abs(cz - lcz) < 0.45 * max(hh, lh, 1.2) and g[0] - L[2] < 1.6 * max(lh, 1.0) and L[0] - g[2] < 1.6 * max(lh, 1.0):
            L[0] = min(L[0], g[0]); L[1] = min(L[1], g[1]); L[2] = max(L[2], g[2]); L[3] = max(L[3], g[3]); L[5] += 1; break
    else: lines.append(g + [1])
for L in sorted(lines, key=lambda r: (-round(r[3]), r[0])):
    if L[5] < 2 and (L[2] - L[0]) < 1.2: continue
    print('cx %7.2f cz %6.2f  w %5.2f h %4.2f n %2d %s' % ((L[0] + L[2]) / 2, (L[1] + L[3]) / 2, L[2] - L[0], L[3] - L[1], L[5], L[4]))
