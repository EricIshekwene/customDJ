"""List p10 elevation paths in unit mm. usage: elev.py <p10.json> rear|front ux0 ux1 [minsize]
rear: silhouette y 67.747-103.503 pt, unit x = 482 - (x-38.268)*s ; front: silhouette y 312.895-348.651, unit x = (x-38.268)*s.  z = (ybase - y)*s"""
import sys, json
S = 482 / (491.812 - 38.268)
d = json.load(open(sys.argv[1])); view = sys.argv[2]; ux0, ux1 = float(sys.argv[3]), float(sys.argv[4])
mn = float(sys.argv[5]) if len(sys.argv) > 5 else 0.8
yb, ytop = (103.503, 60) if view == 'rear' else (348.651, 300)
for i, p in enumerate(d['paths']):
    if not (ytop - 40 < p['y0'] and p['y1'] < yb + 3):
        continue
    xa = (p['x0'] - 38.268) * S; xb = (p['x1'] - 38.268) * S
    if view == 'rear':
        xa, xb = 482 - xb, 482 - xa
    cx = (xa + xb) / 2; w = xb - xa; h = p['h'] * S
    z0 = (yb - p['y1']) * S; z1 = (yb - p['y0']) * S
    if ux0 <= cx <= ux1 and max(w, h) >= mn:
        f = 'F' if p.get('fill') else '-'; c = 'S' if p.get('color') else '-'
        fc = p.get('fill'); fs = '' if not fc else ('W' if min(fc) > 0.9 else ('D' if max(fc) < 0.2 else 'G%.2f' % fc[0]))
        print(f"{i:5d} cx={cx:7.2f} w={w:6.2f} z={z0:6.2f}..{z1:6.2f} zc={(z0+z1)/2:6.2f} h={h:6.2f} {f}{fs}{c} lw={p.get('width') or 0:.2f} {p['types'][:24]}")
