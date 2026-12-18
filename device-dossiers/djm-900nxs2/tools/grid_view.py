"""Render the p.7 drawing (or any page) with a 10 mm panel grid for reading controls.
usage: python3 -I grid_view.py <pdf> <page> <out.png> <x0_mm> <y0_mm> <x1_mm> <y1_mm> [px_per_mm] [--frame X0,Y0,X1 (pt: left, top, right of the 333 mm body)]
Grid in panel mm (origin rear-left corner of the top face; scale = 333 mm over the drawn body width)."""
import sys, pymupdf
from PIL import Image, ImageDraw, ImageFont
pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
x0, y0, x1, y1 = map(float, sys.argv[4:8]); ppm = float(sys.argv[8]) if len(sys.argv) > 8 and not sys.argv[8].startswith('--') else 12
X0, Y0, X1 = 61.226, 69.979, 442.575
if '--frame' in sys.argv: X0, Y0, X1 = map(float, sys.argv[sys.argv.index('--frame') + 1].split(','))
K = 333.0 / (X1 - X0)  # mm per pt
zoom = ppm * K  # px per pt
doc = pymupdf.open(pdf); pg = doc[page - 1]
clip = pymupdf.Rect(X0 + x0 / K, Y0 + y0 / K, X0 + x1 / K, Y0 + y1 / K)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
dr = ImageDraw.Draw(im, 'RGBA')
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
except Exception: f = ImageFont.load_default()
import math
for gx in range(int(math.ceil(x0 / 5) * 5), int(x1) + 1, 5):
    X = (gx - x0) * ppm; dr.line([(X, 0), (X, im.height)], fill=(255, 0, 0, 110 if gx % 10 == 0 else 45), width=1)
    if gx % 10 == 0: dr.text((X + 2, 2), str(gx), fill=(220, 0, 0, 255), font=f)
for gy in range(int(math.ceil(y0 / 5) * 5), int(y1) + 1, 5):
    Y = (gy - y0) * ppm; dr.line([(0, Y), (im.width, Y)], fill=(0, 0, 255, 110 if gy % 10 == 0 else 45), width=1)
    if gy % 10 == 0: dr.text((2, Y + 2), str(gy), fill=(0, 0, 220, 255), font=f)
im.save(out); print(out, im.size)
