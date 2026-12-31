"""Exact key centre and outline sizes from the vector paths: for an approximate centre and half-size window (mm),
collect the stroked straight edges (S paths, 'l' items) and report the distinct outline rectangles (outer to inner).
usage: python3 -I keybox.py <dump.json> x y halfw halfd"""
import sys, json
X0, Y0, K = 46.466, 89.821, 674.0 / (520.25 - 46.466)
d = json.load(open(sys.argv[1])); cx, cy, hw, hd = map(float, sys.argv[2:6])
H, V = [], []
for p in d['paths']:
    if p['fill'] is not None or p['types'] != 'l': continue
    x0, y0, x1, y1 = (p['x0'] - X0) * K, (p['y0'] - Y0) * K, (p['x1'] - X0) * K, (p['y1'] - Y0) * K
    if x0 < cx - hw or x1 > cx + hw or y0 < cy - hd or y1 > cy + hd: continue
    if y1 - y0 < 0.02 and x1 - x0 > 1.5: H.append((round(y0, 2), round(x0, 2), round(x1, 2)))
    if x1 - x0 < 0.02 and y1 - y0 > 1.5: V.append((round(x0, 2), round(y0, 2), round(y1, 2)))
top = sorted([h for h in H if h[0] < cy]); bot = sorted([h for h in H if h[0] > cy], reverse=True)
lef = sorted([v for v in V if v[0] < cx]); rig = sorted([v for v in V if v[0] > cx], reverse=True)
n = min(len(top), len(bot), len(lef), len(rig))
for i in range(n):
    x0, x1, y0, y1 = lef[i][0], rig[i][0], top[i][0], bot[i][0]
    print('outline %d: x %.2f..%.2f y %.2f..%.2f  -> centre (%.2f, %.2f)  size %.2f x %.2f' % (i, x0, x1, y0, y1, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0))
