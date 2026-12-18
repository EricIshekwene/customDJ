"""Round shapes (jacks, knobs, nuts) and filled boxes on the face elevations, in mm.
usage: python3 -I tools/face_shapes.py <10|11>   x = from the viewer's left; for p.11 (rear) also top-frame x = 267 - x."""
import sys, os, json
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pg = int(sys.argv[1]); v = json.load(open(os.path.join(DEV, 'work', 'v%d.json' % pg))); o = v['paths'][3]
k = 267.0 / o['w']; ox, ob = o['x0'], o['y1']
def col(c): return None if c is None else '#%02x%02x%02x' % tuple(int(round(t * 255)) for t in c)
seen = set()
for p in v['paths'][4:]:
    c = p.get('color')
    if c and c[0] > 0.85 and c[1] < 0.2: continue
    if c == [1.0, 1.0, 1.0] and (p.get('width') or 0) >= 1.9: continue
    w, h = p['w'] * k, p['h'] * k; x = ((p['x0'] + p['x1']) / 2 - ox) * k; z = (ob - (p['y0'] + p['y1']) / 2) * k
    if z > 86.5 or z < 0: continue
    t = p['types']; rnd = 'c' in t and w >= 2.5 and abs(w - h) < 0.12 * w
    box = w >= 3 and h >= 2 and p.get('fill') is not None and col(p['fill']) not in ('#d1d3d4', '#dcdddd')
    if not (rnd or box): continue
    key = (round(x, 1), round(z, 1), round(w, 1), round(h, 1))
    if key in seen: continue
    seen.add(key)
    extra = '  top-x %.2f' % (267 - x) if pg == 11 else ''
    print('%s x %7.2f z %6.2f  %6.2f x %6.2f %-10s fill=%s col=%s #%d%s' % ('O' if rnd else 'B', x, z, w, h, t[:10], col(p.get('fill')), col(c), p['i'], extra))
