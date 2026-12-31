"""List the paths of the manual's top-panel page (DRI1551B p.5) in panel mm.
usage: python3 -I shapes.py <pdf> <page> <out.json> [x0_mm y0_mm x1_mm y1_mm]   (prints shapes whose centre is in the window)
Scale: the body silhouette path (97.794 to 403.937 pt, path centre line) = published width 482 mm.
y = 0 at the silhouette's rear edge (122.381 pt)."""
import sys, json
import pymupdf
X0, X1, Y0 = 97.794, 403.937, 122.381
K = 482.0 / (X1 - X0)
def mm(x, y): return round((x - X0) * K, 3), round((y - Y0) * K, 3)
a = sys.argv[1:]; pg = pymupdf.open(a[0])[int(a[1]) - 1]; out = a[2]
win = list(map(float, a[3:7])) if len(a) >= 7 else None
res = []
for i, dr in enumerate(pg.get_drawings()):
    r = dr['rect']; cx, cy = mm((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
    types = ''.join(it[0] for it in dr['items'])
    f = dr.get('fill'); s = dr.get('color')
    fill = None if f is None else ('D' if max(f) < 0.3 else ('W' if min(f) > 0.95 else 'L'))
    stroke = None if s is None else ('D' if max(s) < 0.3 else ('W' if min(s) > 0.95 else 'L'))
    e = {'i': i, 'cx': cx, 'cy': cy, 'w': round(r.width * K, 3), 'h': round(r.height * K, 3), 'fill': fill, 'stroke': stroke,
         'lw': round((dr.get('width') or 0) * K, 3), 'types': types, 'x0': mm(r.x0, r.y0)[0], 'y0': mm(r.x0, r.y0)[1], 'x1': mm(r.x1, r.y1)[0], 'y1': mm(r.x1, r.y1)[1]}
    res.append(e)
spans = []
for b in pg.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for s in l['spans']:
            if s['text'].strip():
                x0, y0 = mm(s['bbox'][0], s['bbox'][1]); x1, y1 = mm(s['bbox'][2], s['bbox'][3]); spans.append({'text': s['text'], 'bbox': [x0, y0, x1, y1], 'size_mm': round(s['size'] * K, 2)})
json.dump({'k_mm_per_pt': K, 'x0_pt': X0, 'y0_pt': Y0, 'paths': res, 'text': spans}, open(out, 'w'))
print(len(res), 'paths; K =', K)
if win:
    for e in res:
        if win[0] <= e['cx'] <= win[2] and win[1] <= e['cy'] <= win[3]:
            print(f"{e['i']:5d} c=({e['cx']:7.2f},{e['cy']:7.2f}) {e['w']:6.2f}x{e['h']:6.2f} f={e['fill']} s={e['stroke']} lw={e['lw']:.2f} {e['types'][:30]}")
