"""Render a region of a PDF page at high dpi. usage: python3 -I tools/crop_pdf.py <pdf> <page> x0 y0 x1 y1 (pt) <out.png> [dpi]"""
import sys, pymupdf
pdf, pg = sys.argv[1], int(sys.argv[2]); x0, y0, x1, y1 = map(float, sys.argv[3:7]); out = sys.argv[7]; dpi = int(sys.argv[8]) if len(sys.argv) > 8 else 800
doc = pymupdf.open(pdf); page = doc[pg - 1]
page.get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0, y0, x1, y1)).save(out); print(out)
