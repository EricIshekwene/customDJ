"""Read every vector path and text span of the quick-start top drawing (DRH1701A p.1) in top-panel mm.
usage: python3 -I tools/features.py  -> work/features.json
Scale: body width 292.311 pt = published 407.4 mm (k = 1.393721 mm/pt); origin = rear-left corner of the top face
(627.703, 103.904 pt). Circles are paths of 4+ Bezier curves with a square bbox; groups of concentric circles are merged."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vec import load
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(HERE, 'raw/manuals/DJM_A9_DRH1701A_quickstart_manual.pdf')
X0, Y0, K = 627.703, 103.904, 407.4 / (920.014 - 627.703)
def mm(x, y): return ((x - X0) * K, (y - Y0) * K)
paths, spans = load(PDF, 1)
feats = []
for i, p in enumerate(paths):
    x0, y0, x1, y1 = p['bbox']
    if x1 < X0 - 5 or x0 > 925 or y1 < 75 or y0 > 412: continue
    a = mm(x0, y0); b = mm(x1, y1); w, d = b[0] - a[0], b[1] - a[1]
    t = p['types']; nc = t.count('c'); nl = t.count('l')
    kind = 'other'
    if nc >= 4 and nl == 0 and abs(w - d) < max(0.06 * max(w, d), 0.15): kind = 'circle'
    elif t == 're' or (nl == 4 and nc == 0 and len(t) == 4): kind = 'rect'
    elif nc == 4 and nl == 4: kind = 'rrect'
    feats.append({'i': i, 'kind': kind, 'x': round((a[0] + b[0]) / 2, 3), 'y': round((a[1] + b[1]) / 2, 3), 'w': round(w, 3), 'd': round(d, 3),
                  'types': t[:40], 'fill': [round(c, 2) for c in p['fill']] if p['fill'] else None,
                  'stroke': [round(c, 2) for c in p['color']] if p['color'] else None, 'lw': round(p['width'] * K, 3) if p['width'] else None})
txt = []
for s in spans:
    x0, y0, x1, y1 = s['bbox']
    if x1 < X0 - 5 or x0 > 925 or y1 < 75 or y0 > 412: continue
    a = mm(x0, y0); b = mm(x1, y1)
    txt.append({'text': s['text'], 'x': round((a[0] + b[0]) / 2, 2), 'y': round((a[1] + b[1]) / 2, 2), 'w': round(b[0] - a[0], 2), 'h': round(b[1] - a[1], 2), 'size_mm': round(s['size'] * K, 2)})
os.makedirs(os.path.join(HERE, 'work'), exist_ok=True)
json.dump({'k_mm_per_pt': K, 'origin_pt': [X0, Y0], 'paths': feats, 'text': txt}, open(os.path.join(HERE, 'work/features.json'), 'w'))
import collections
print(len(feats), 'paths', collections.Counter(f['kind'] for f in feats), len(txt), 'text spans')
