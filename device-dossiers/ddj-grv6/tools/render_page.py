"""Render one PDF page to PNG at a given zoom (private working image).  usage: python3 -I render_page.py <pdf> <page 1-based> <zoom> <out.png> [x0 y0 x1 y1 clip in pt]"""
import sys
import pymupdf
doc = pymupdf.open(sys.argv[1]); pg = doc[int(sys.argv[2]) - 1]; z = float(sys.argv[3])
clip = pymupdf.Rect(*map(float, sys.argv[5:9])) if len(sys.argv) > 8 else None
pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip, alpha=False); pix.save(sys.argv[4]); print(sys.argv[4], pix.width, pix.height)
