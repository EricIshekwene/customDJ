"""Silhouettes standing above the top face on the manual's front (p.36) or rear (p.34) elevation, in mm.
usage: python3 -I elevation.py <pdf> <page> <x0_pt> <x1_pt> <top_line_pt> [--rear]
Scale: the body outline width (x0..x1) = published 482 mm. Rear view is mirrored: x is reported in the unit frame
(from the unit's left, as on the top panel) when --rear is given."""
import sys
import pymupdf as fitz
a = sys.argv[1:]; pdf, page = a[0], int(a[1]); X0, X1, TL = map(float, a[2:5]); rear = '--rear' in a
K = 482.0 / (X1 - X0)
rows = []
for i, dr in enumerate(fitz.open(pdf)[page - 1].get_drawings()):
    r = dr['rect']
    if r.y0 >= TL - 0.05 or r.y1 > TL + 2 or r.width > 300: continue
    f = dr.get('fill')
    if f and f[0] > 0.9 and f[1] < 0.3: continue
    xc = ((r.x0 + r.x1) / 2 - X0) * K
    if rear: xc = 482 - xc
    rows.append((round(xc, 2), round(r.width * K, 2), round((TL - r.y0) * K, 2), round((TL - r.y1) * K, 2), ''.join(it[0] for it in dr['items'])[:16], 'L' if f and f[0] > 0.5 else ('D' if f else '-'), i))
rows.sort()
for row in rows:
    if row[1] > 1.5: print('x=%7.2f w=%6.2f top=%6.2f bottom=%6.2f %-16s %s #%d' % row)
