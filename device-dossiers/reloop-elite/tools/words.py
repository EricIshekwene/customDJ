"""Group small filled glyph paths of the p.14 top drawing into words (legend boxes) in mm.
usage: python3 -I tools/words.py work/v14.json [x0 y0 x1 y1]"""
import sys, json
OX, OY, K = 71.007, 101.828, 290.0 / 467.433
d = json.load(open(sys.argv[1])); R = list(map(float, sys.argv[2:6])) if len(sys.argv) > 5 else [-5, -5, 295, 420]
g = []
for p in d['paths']:
    if not p['fill'] or p['color']: continue
    X0, Y0, X1, Y1 = (p['x0'] - OX) * K, (p['y0'] - OY) * K, (p['x1'] - OX) * K, (p['y1'] - OY) * K
    w, h = X1 - X0, Y1 - Y0
    if h > 3.2 or w > 6 or h < 0.5: continue
    if abs(w - 0.64) < 0.05 and abs(h - 0.61) < 0.06: continue  # pattern dots
    if abs(w - 0.56) < 0.05: continue  # oled pixels
    cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
    if not (R[0] <= cx <= R[2] and R[1] <= cy <= R[3]): continue
    g.append([X0, Y0, X1, Y1, round(p['fill'][0], 2)])
g.sort()
words = []
for q in g:
    for wd in words:
        if wd[4] == q[4] and abs((wd[1] + wd[3]) / 2 - (q[1] + q[3]) / 2) < 0.9 and q[0] - wd[2] < 1.3 and q[0] >= wd[0] - 0.3 and abs((wd[3] - wd[1]) - (q[3] - q[1])) < 1.6:
            wd[0] = min(wd[0], q[0]); wd[1] = min(wd[1], q[1]); wd[2] = max(wd[2], q[2]); wd[3] = max(wd[3], q[3]); wd[5] += 1; break
    else: words.append(q + [1])
words.sort(key=lambda w: (round(w[1] / 2), w[0]))
for w in words:
    if w[5] >= 1: print('x %6.2f..%6.2f  y %6.2f..%6.2f  c (%6.2f, %6.2f) h %.2f  fill %.2f n %d' % (w[0], w[2], w[1], w[3], (w[0] + w[2]) / 2, (w[1] + w[3]) / 2, w[3] - w[1], w[4], w[5]))
