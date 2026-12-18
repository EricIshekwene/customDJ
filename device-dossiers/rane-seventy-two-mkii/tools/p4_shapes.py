"""List the shapes on the user-guide p.4 vector drawing in panel mm.
usage: python3 -I p4_shapes.py work/p4.json [filter]
Scale: the body's outer outline lines (x 42.31..353.03 pt) are the published 285 mm width -> 0.917224 mm per pt;
origin = the outline's rear-left corner (42.31, 90.03 pt)."""
import sys, json
OX, OY = 42.312, 90.035
K = 285.0 / (353.029 - 42.312)
def mm(x, y): return ((x - OX) * K, (y - OY) * K)
d = json.load(open(sys.argv[1])); P = d['paths']
flt = sys.argv[2] if len(sys.argv) > 2 else ''
rows = []
for i, p in enumerate(P):
    x0, y0 = mm(p['x0'], p['y0']); x1, y1 = mm(p['x1'], p['y1'])
    fill = p['fill'] and round(p['fill'][0], 2); col = p['color'] and round(p['color'][0], 2)
    rows.append((i, round((x0 + x1) / 2, 2), round((y0 + y1) / 2, 2), round(x1 - x0, 2), round(y1 - y0, 2), p['types'][:12], fill, col, p['width'] and round(p['width'], 3)))
if __name__ == '__main__':
    for r in rows:
        if flt == 'closed' and not (r[3] > 2 and r[4] > 2): continue
        print(*r)
    print('K', K)
