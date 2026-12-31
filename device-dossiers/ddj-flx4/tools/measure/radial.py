"""For ring-shaped paths (a stroked circle saved as a filled ring), give the outer, inner and mid-line diameter in mm.
usage: python3 -I radial.py <pdf> <page> x0 y0 x1 y1 [min_mm]   (window in panel mm, p.11 scale)"""
import sys, math
import pymupdf as fitz
pdf, page = sys.argv[1], int(sys.argv[2]); wx0, wy0, wx1, wy1 = map(float, sys.argv[3:7]); mn = float(sys.argv[7]) if len(sys.argv) > 7 else 2
X0, Y0 = 65.939, 120.72; K = 482.0 / (450.454 - 65.939)
for i, dr in enumerate(fitz.open(pdf)[page - 1].get_drawings()):
    r = dr['rect']; cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2; mx, my = (cx - X0) * K, (cy - Y0) * K
    if not (wx0 <= mx <= wx1 and wy0 <= my <= wy1) or max(r.width, r.height) * K < mn: continue
    f = dr.get('fill')
    if f and f[0] > 0.9 and f[1] < 0.3: continue
    pts = [p for it in dr['items'] for p in it[1:] if hasattr(p, 'x')]
    ds = [math.hypot(p.x - cx, p.y - cy) * K for p in pts] or [0]
    print(f"{i:5d} c=({mx:7.2f},{my:7.2f}) bbox {r.width*K:6.2f}x{r.height*K:6.2f}  r_out {max(ds):6.2f} r_in {min(ds):6.2f}  mid_dia {max(ds)+min(ds):6.2f}  {''.join(it[0] for it in dr['items'])[:18]} fill={'D' if f and f[0]<0.3 else ('L' if f and f[0]<0.95 else ('W' if f else '-'))}")
