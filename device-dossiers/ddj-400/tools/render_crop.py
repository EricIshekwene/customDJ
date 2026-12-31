"""Render a PDF page region at high dpi. usage: render_crop.py <pdf> <page> <x0,y0,x1,y1 pt> <dpi> <out.png>"""
import sys, pymupdf
pdf, page, box, dpi, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], int(sys.argv[4]), sys.argv[5]
doc = pymupdf.open(pdf); pg = doc[page - 1]
pix = pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(*box)); pix.save(out); print(out, pix.width, pix.height, dpi / 72, 'px/pt')
