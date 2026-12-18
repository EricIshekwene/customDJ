"""Render a clip of a PDF page to PNG (for reading the vector drawing by eye).
usage: python3 -I crop_pdf.py <pdf> <page 1-based> <x0,y0,x1,y1 pt> <out.png> [dpi]"""
import sys, pymupdf
doc = pymupdf.open(sys.argv[1]); pg = doc[int(sys.argv[2]) - 1]
x0, y0, x1, y1 = map(float, sys.argv[3].split(','))
dpi = int(sys.argv[5]) if len(sys.argv) > 5 else 600
pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0, y0, x1, y1)).save(sys.argv[4]); print('wrote', sys.argv[4], dpi / 72, 'px/pt')
