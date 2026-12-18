"""Render a region of a PDF page (also outside the mediabox) at a given scale.
usage: python3 -I render_region.py <pdf> <page1> <x0,y0,x1,y1 pt> <px_per_pt> <out.png>"""
import sys, pymupdf
pdf, pno, rect, k, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], float(sys.argv[4]), sys.argv[5]
doc = pymupdf.open(pdf); pg = doc[pno - 1]
print('rotation', pg.rotation, 'mediabox', pg.mediabox, 'cropbox', pg.cropbox)
big = pymupdf.Rect(min(0, rect[0]), min(0, rect[1]), max(pg.mediabox.x1, rect[2]), max(pg.mediabox.y1, rect[3]))
pg.set_mediabox(big)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(k, k), clip=pymupdf.Rect(*rect), alpha=False)
pix.save(out); print(out, pix.width, pix.height)
