"""Shapes on a face (below the top line) of the front (p.36) or rear (p.34) elevation: x in the unit frame (from the
unit's left as on top), x_rear_view (from the viewer's left on the rear), z above the desk (foot bottom).
usage: python3 -I face.py <pdf> <page> <x0_pt> <x1_pt> <top_line_pt> <desk_pt> [--rear] [min_mm]"""
import sys, math
import pymupdf as fitz
a = sys.argv[1:]; pdf, page = a[0], int(a[1]); X0, X1, TL, DESK = map(float, a[2:6]); rear = '--rear' in a
mn = float([v for v in a[6:] if not v.startswith('--')][0]) if len([v for v in a[6:] if not v.startswith('--')]) else 1.0
K = 482.0 / (X1 - X0)
for i, dr in enumerate(fitz.open(pdf)[page - 1].get_drawings()):
    r = dr['rect']
    if r.y0 < TL - 0.3 or r.y1 > DESK + 0.5 or r.width > 300 or max(r.width, r.height) * K < mn: continue
    f = dr.get('fill')
    if f and f[0] > 0.9 and f[1] < 0.3: continue
    u = ((r.x0 + r.x1) / 2 - X0) * K; x = 482 - u if rear else u
    print('x=%7.2f u=%7.2f z=%6.2f  w=%6.2f h=%6.2f %-14s %s #%d' % (x, u, (DESK - (r.y0 + r.y1) / 2) * K, r.width * K, r.height * K, ''.join(it[0] for it in dr['items'])[:14], 'L' if f and f[0] > 0.5 else ('D' if f else '-'), i))
