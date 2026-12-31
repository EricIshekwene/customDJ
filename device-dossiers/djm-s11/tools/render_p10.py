"""Render the p.10 top drawing to work/p10_render.png and print the overlay scale/origin.
usage: python3 -I tools/render_p10.py [zoom px/pt]"""
import sys, os
import pymupdf as fitz
DEV = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
z = float(sys.argv[1]) if len(sys.argv) > 1 else 8.0
X0, Y0, K = 161.497, 175.624, 267.0 / (345.757 - 161.497)
pg = fitz.open(os.path.join(DEV, 'raw/manuals/DJM_S11_DRI1653B_manual_EN.pdf'))[9]
cx0, cy0 = 150.0, 160.0
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(cx0, cy0, 358.0, 495.0))
pix.save(os.path.join(DEV, 'work', 'p10_render.png'))
print('--scale %.4f --origin %.1f,%.1f' % (z / K, (X0 - cx0) * z, (Y0 - cy0) * z), pix.width, pix.height)
