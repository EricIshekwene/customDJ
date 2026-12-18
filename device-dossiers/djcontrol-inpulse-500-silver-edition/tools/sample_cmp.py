"""Median colours of panel regions on a reference and on our render shot with the same solved camera.
usage: python3 -I tools/sample_cmp.py <dossier> <solved.json> <ref.jpg> <render.jpg>"""
import json, math, sys
import numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); cam = json.load(open(sys.argv[2]))
W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos, look, up = (np.array(list(map(float, q[k].split(',')))) for k in ('pos', 'look', 'up'))
w, h = cam['size']; f = h / 2 / math.tan(math.radians(float(q['fov'])) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
def P(x, y):
    p = np.array([x - W / 2, TOP, y - D / 2]) - pos; zc = p @ fwd; return (w / 2 + f * (p @ r) / zc, h / 2 - f * (p @ u) / zc)
A = np.asarray(Image.open(sys.argv[3]).convert('RGB')).astype(float); B = np.asarray(Image.open(sys.argv[4]).convert('RGB').resize((w, h))).astype(float)
regions = {'centre_low': (250, 240, 292, 262), 'centre_mid': (240, 182, 300, 196), 'mic_col': (186, 110, 192, 130), 'master_col': (350, 130, 358, 150),
           'fx_strip': (250, 152, 262, 160), 'deck_l': (20, 30, 60, 40), 'vu_window': (262, 75, 280, 80)}
for k, (x0, y0, x1, y1) in regions.items():
    pts = [P(x, y) for x in (x0, x1) for y in (y0, y1)]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    sl = (slice(int(min(ys)), int(max(ys))), slice(int(min(xs)), int(max(xs))))
    ra = np.median(A[sl].reshape(-1, 3), 0); rb = np.median(B[sl].reshape(-1, 3), 0)
    print(f"{k:12s} ref #{int(ra[0]):02x}{int(ra[1]):02x}{int(ra[2]):02x}  ours #{int(rb[0]):02x}{int(rb[1]):02x}{int(rb[2]):02x}")
