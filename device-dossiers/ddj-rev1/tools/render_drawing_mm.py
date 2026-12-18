"""Render the QS p.3 top drawing with a mm grid (private work image). usage: python3 -I render_drawing_mm.py <out.png> [px_per_mm]"""
import sys, os, pymupdf
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__)); from qs3_common import X0, Y0, X1, Y1, K, ROOT
out = sys.argv[1]; s = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
doc = pymupdf.open(os.path.join(ROOT, 'raw/manuals/DDJ_REV1_DRH1667A_quickstart_manual.pdf')); pg = doc[2]
z = s * K  # px per pt
m = 8 / K  # 8 mm margin in pt
pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=pymupdf.Rect(X0 - m, Y0 - m, X1 + m, Y1 + m), alpha=False)
pix.save(out); im = Image.open(out).convert('RGB'); dr = ImageDraw.Draw(im); o = 8 * s
for xm in range(0, 527, 10):
    dr.line([(o + xm * s, 0), (o + xm * s, im.height)], fill=(255, 0, 0) if xm % 50 == 0 else (255, 170, 170), width=1)
for ym in range(0, 252, 10):
    dr.line([(0, o + ym * s), (im.width, o + ym * s)], fill=(255, 0, 0) if ym % 50 == 0 else (255, 170, 170), width=1)
for xm in range(0, 527, 50): dr.text((o + xm * s + 2, 2), str(xm), fill=(200, 0, 0))
for ym in range(0, 252, 50): dr.text((2, o + ym * s + 2), str(ym), fill=(200, 0, 0))
im.save(out); print(out, im.size, 'origin px', o, 'px/mm', s)
