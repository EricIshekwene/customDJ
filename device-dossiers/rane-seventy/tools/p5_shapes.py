"""List the shapes on the user-guide v1.3 p.5 vector drawing (top panel) in panel mm.
usage: python3 -I tools/p5_shapes.py work/p5.json [min_mm] [x0 y0 x1 y1 window mm]
Scale: the body outline lines x 38.58..357.36 pt = published 285 mm -> 0.894033 mm per pt; origin = the outline's
rear-left corner (38.58, 91.14 pt). Prints: index, cx, cy, w, d (mm), path types, fill, stroke colour, stroke width."""
import sys, json
OX, OY = 38.58, 91.14
K = 285.0 / (357.36 - 38.58)
def mm(x, y): return ((x - OX) * K, (y - OY) * K)
if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); P = d['paths']
    mins = float(sys.argv[2]) if len(sys.argv) > 2 else 0
    win = list(map(float, sys.argv[3:7])) if len(sys.argv) > 6 else [-5, -5, 300, 420]
    for i, p in enumerate(P):
        x0, y0 = mm(p['x0'], p['y0']); x1, y1 = mm(p['x1'], p['y1'])
        w, h = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if w < mins and h < mins: continue
        if not (win[0] <= cx <= win[2] and win[1] <= cy <= win[3]): continue
        fill = p['fill'] and round(p['fill'][0], 2); col = p['color'] and round(p['color'][0], 2)
        print(i, round(cx, 2), round(cy, 2), round(w, 2), round(h, 2), p['types'][:14], fill, col, p['width'] and round(p['width'], 3))
    print('K', K)
