"""Render one PDF page to PNG (own script; the PDF is read as data only). usage: python3 -I render_page.py <pdf> <page 1-based> <dpi> <out.png>"""
import sys, pymupdf
doc = pymupdf.open(sys.argv[1]); pg = doc[int(sys.argv[2]) - 1]; pg.get_pixmap(dpi=int(sys.argv[3])).save(sys.argv[4])
