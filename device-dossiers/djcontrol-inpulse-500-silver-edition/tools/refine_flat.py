"""Find dark round marks (screw heads) on the silver plate near their projected place.
usage: python3 -I tools/refine_flat.py <dossier> <solved.json> <image> [win]
Prints {"xyz": [x, h, y], "px": [...]} rows for the points file; centroid of the dark pixels in a window round the projection."""
import json, math, sys
import numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); cam = json.load(open(sys.argv[2])); im = np.asarray(Image.open(sys.argv[3]).convert('L')).astype(float)
win = int(sys.argv[4]) if len(sys.argv) > 4 else 9
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos, look, up = (np.array(list(map(float, q[k].split(',')))) for k in ('pos', 'look', 'up'))
w, h = cam['size']; f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
def P(x, y, hh=0.0):
    p = np.array([x - W / 2, TOP + hh, y - D / 2]) - pos; zc = p @ fwd
    return (w / 2 + f * (p @ r) / zc, h / 2 - f * (p @ u) / zc)
scr = [s for p in d['top_panel']['panels_and_prints'] for s in (p.get('screws') or [])]
for s in scr:
    px, py = P(*s); x0, y0 = int(px) - win, int(py) - win
    if x0 < 0 or y0 < 0 or x0 + 2 * win >= im.shape[1] or y0 + 2 * win >= im.shape[0]: continue
    a = im[y0:y0 + 2 * win + 1, x0:x0 + 2 * win + 1]; bg = np.percentile(a, 80); lo = a.min()
    m = a < lo + 0.4 * (bg - lo); ys, xs = np.nonzero(m)
    if bg - lo < 60 or len(xs) < 4: print('#', s, 'no contrast', round(bg - lo)); continue
    cx, cy = xs.mean() + x0, ys.mean() + y0
    print(json.dumps({'xyz': [s[0], TOP + 0.1, s[1]], 'px': [round(cx, 1), round(cy, 1)], 'note': f'screw {s}, {len(xs)} px, projected {px:.1f},{py:.1f}'}))
