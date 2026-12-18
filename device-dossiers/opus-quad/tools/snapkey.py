"""Snap a rectangular key to its outline on the dimension sheet (line segments), panel mm.
usage: python3 -I snapkey.py <feat_top.json> <keys.json> <out.json>
keys.json: [[id, x, y, w, d], ...] approximate; out: id -> outer x0,x1,y0,y1 from the outermost edge segments."""
import json, sys
F = json.load(open(sys.argv[1])); keys = json.load(open(sys.argv[2]))
H = [f for f in F if f['types'] == 'l' and f['d'] < 0.05 and f['w'] > 1]
V = [f for f in F if f['types'] == 'l' and f['w'] < 0.05 and f['d'] > 1]
out = {}
for k, x, y, w, d in keys:
    hs = [f for f in H if abs(f['x'] - x) < 2.5 and 0.45 * w < f['w'] < 1.15 * w and abs(f['y'] - y) < d / 2 + 2.5]
    vs = [f for f in V if abs(f['y'] - y) < 2.5 and 0.35 * d < f['d'] < 1.15 * d and abs(f['x'] - x) < w / 2 + 2.5]
    if not hs or not vs: out[k] = None; print(k, 'no snap', len(hs), len(vs)); continue
    y0, y1 = min(f['y'] for f in hs), max(f['y'] for f in hs); x0, x1 = min(f['x'] for f in vs), max(f['x'] for f in vs)
    hl = max(f['w'] for f in hs); vl = max(f['d'] for f in vs)
    out[k] = {'x': round((x0 + x1) / 2, 2), 'y': round((y0 + y1) / 2, 2), 'w': round(x1 - x0, 2), 'd': round(y1 - y0, 2), 'flat_w': round(hl, 2), 'flat_d': round(vl, 2)}
    print(f"{k:22s} x={out[k]['x']:7.2f} y={out[k]['y']:7.2f} w={out[k]['w']:6.2f} d={out[k]['d']:6.2f} (edges {hl:.2f} x {vl:.2f})  approx ({x},{y})")
json.dump(out, open(sys.argv[3], 'w'), indent=0)
