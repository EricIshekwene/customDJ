"""Silhouette heights in a front/rear elevation: min y of paths per x bin. usage: python3 -I tools/elev.py work/p7.json x0pt x1pt ytop_of_plate_pt mm_per_pt y_lo y_hi"""
import json, sys
d = json.load(open(sys.argv[1])); x0, x1, yt, k, ylo, yhi = map(float, sys.argv[2:8])
bins = {}
for p in d['paths']:
    if p['y1'] > yhi or p['y0'] < ylo: continue
    for (px, py) in p['pts']:
        if x0 <= px <= x1 and ylo <= py <= yt:
            b = round((px - x0) * k)
            bins[b] = min(bins.get(b, 1e9), py)
prev = None
for b in sorted(bins):
    h = round((yt - bins[b]) * k, 1)
    print(b, h)
