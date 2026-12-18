"""Render the p.8 top drawing (clip around the unit) at a given zoom and print the overlay scale and origin.
usage: python3 -I tools/render_p8.py <out.png> [zoom=8]"""
import sys, os
import pymupdf as fitz
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
X0, Y0, X1, Y1 = 162.074, 168.829, 369.33, 464.066   # p.8 body outline (path 338), pt
K = 245.0 / (X1 - X0)
out = sys.argv[1]; z = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
pg = fitz.open(os.path.join(DEV, 'raw/manuals/DJM_S5_DRI1776A_manual.pdf'))[7]
clip = fitz.Rect(X0 - 12, Y0 - 12, X1 + 12, Y1 + 18)
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip); pix.save(out)
print(out, pix.width, pix.height, 'scale_px_per_mm %.5f' % (z / K), 'origin %.2f,%.2f' % (12 * z, 12 * z))
