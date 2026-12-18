"""Render the cleaned vector page (from fw_vector_render.py) in unit millimetres.

usage: python3 -I render_mm.py <clean.pdf> <out.png> [px_per_mm=10] [margin_mm=20]
Pixel (0,0) = unit point (-margin, -margin) mm; px = (mm + margin) * px_per_mm.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import X0_PT, Y0_PT, S, W_MM, D_MM
import pymupdf as fitz
src, out = sys.argv[1:3]
ppm = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
M = float(sys.argv[4]) if len(sys.argv) > 4 else 20.0
doc = fitz.open(src); pg = doc[0]
# clean page origin is (320, 540) pt of the original page
ox, oy = X0_PT - 320 - M / S, Y0_PT - 540 - M / S
zoom = ppm * S
clip = fitz.Rect(ox, oy, ox + (W_MM + 2 * M) / S, oy + (D_MM + 2 * M) / S)
pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip, alpha=False)
pix.save(out)
print(out, pix.width, pix.height, 'px;', ppm, 'px/mm; margin', M, 'mm')
