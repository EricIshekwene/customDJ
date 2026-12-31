"""Render the manual's top-panel vector page (p6) at a known px/mm with a mm grid, for reading controls.
usage: python3 -I render_p6.py <pdf> <out.png> [px_per_mm] [--grid]
Scale: body outline x 36.878..557.529 pt = published width 674 mm (k = 1.29454 mm/pt); origin = rear-left corner (36.878, 114.916) pt."""
import sys
import pymupdf as fitz
from PIL import Image, ImageDraw
X0, Y0, X1, Y1 = 36.878, 114.916, 557.529, 359.25
K = 674.0 / (X1 - X0)
def main():
    pdf, out = sys.argv[1], sys.argv[2]; ppm = float(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else 4.0
    doc = fitz.open(pdf); pg = doc[5]; zoom = ppm * K  # px per pt
    clip = fitz.Rect(X0 - 4, Y0 - 4, X1 + 4, Y1 + 4)
    pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip)
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    if '--grid' in sys.argv:
        dr = ImageDraw.Draw(im, 'RGBA'); ox, oy = 4 * zoom, 4 * zoom
        for mm in range(0, 680, 10):
            c = (255, 0, 0, 110) if mm % 50 == 0 else (0, 120, 255, 60)
            dr.line([(ox + mm * ppm, 0), (ox + mm * ppm, im.height)], fill=c, width=1)
        for mm in range(0, 320, 10):
            c = (255, 0, 0, 110) if mm % 50 == 0 else (0, 120, 255, 60)
            dr.line([(0, oy + mm * ppm), (im.width, oy + mm * ppm)], fill=c, width=1)
    im.save(out); print(out, im.size, 'origin px', round(4 * zoom, 2), 'px/mm', ppm)
main()
