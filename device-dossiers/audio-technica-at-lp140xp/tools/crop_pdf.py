"""Render a clip of a PDF page: python3 -I crop_pdf.py <pdf> <page1> x0 y0 x1 y1 dpi out.png"""
import sys, pymupdf as fitz
pdf, pg, x0, y0, x1, y1, dpi, out = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:7]), int(sys.argv[7]), sys.argv[8]
doc = fitz.open(pdf); p = doc[pg - 1]
p.get_pixmap(dpi=dpi, clip=fitz.Rect(x0, y0, x1, y1)).save(out); print(out)
