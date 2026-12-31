"""Find long thin printed lines on the maker top render (scaled to the drawing: origin 73,85 px, 9.077 px/mm).
usage: python3 -I tools/render_lines.py > work/render-lines.txt   (mm coordinates; photo-tag)"""
import sys, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
im = np.asarray(Image.open(os.path.join(ROOT, 'raw/diagrams/extracted_userguide-TopPanelOverview-svg_embedded_0.jpg')).convert('L')).astype(int)
OX, OY, K = 73, 85, 9.077
dark = im < 90
def runs(v, minlen):
    out = []; i = 0; n = len(v)
    while i < n:
        if v[i]:
            j = i
            while j < n and v[j]: j += 1
            if j - i >= minlen: out.append((i, j))
            i = j
        else: i += 1
    return out
H, W = dark.shape; minlen = int(12 * K)
# vertical: per column runs, then merge adjacent columns
vl = []
for x in range(W):
    for a, b in runs(dark[:, x], minlen): vl.append((x, a, b))
# group by overlapping
vl.sort(); groups = []
for x, a, b in vl:
    for g in groups:
        if x - g['x1'] <= 1 and abs(a - g['a']) < 15 and abs(b - g['b']) < 15: g['x1'] = x; g['a'] = min(g['a'], a); g['b'] = max(g['b'], b); break
    else: groups.append({'x0': x, 'x1': x, 'a': a, 'b': b})
for g in groups:
    w = (g['x1'] - g['x0'] + 1) / K
    if w < 1.0: print(f"V x={((g['x0'] + g['x1']) / 2 - OX) / K:7.2f} y={(g['a'] - OY) / K:7.2f}..{(g['b'] - OY) / K:7.2f} w={w:.2f}")
hl = []
for y in range(H):
    for a, b in runs(dark[y, :], minlen): hl.append((y, a, b))
hl.sort(); groups = []
for y, a, b in hl:
    for g in groups:
        if y - g['y1'] <= 1 and abs(a - g['a']) < 15 and abs(b - g['b']) < 15: g['y1'] = y; g['a'] = min(g['a'], a); g['b'] = max(g['b'], b); break
    else: groups.append({'y0': y, 'y1': y, 'a': a, 'b': b})
for g in groups:
    w = (g['y1'] - g['y0'] + 1) / K
    if w < 1.0: print(f"H y={((g['y0'] + g['y1']) / 2 - OY) / K:7.2f} x={(g['a'] - OX) / K:7.2f}..{(g['b'] - OX) / K:7.2f} w={w:.2f}")
