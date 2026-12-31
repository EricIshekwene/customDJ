"""Render a clip of a PDF page at a given zoom.
usage: python3 -I crop_pdf.py <pdf> <page 1-based> x0 y0 x1 y1 (pt) <zoom px/pt> <out.png>"""
import sys
import pymupdf as fitz
a = sys.argv[1:]
doc = fitz.open(a[0]); pg = doc[int(a[1]) - 1]
x0, y0, x1, y1 = map(float, a[2:6]); z = float(a[6])
pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(x0, y0, x1, y1)); pix.save(a[7]); print(a[7], pix.width, pix.height)
