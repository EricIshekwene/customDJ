"""Render the manual's top drawing (p.12) cropped to the unit, for the layout overlay; also a blank sheet at the same scale.
usage: python3 -I render_p12.py <pdf> <out.png> <blank.png> ; prints the overlay scale (px/mm) and origin (rear-left corner px)."""
import sys, pymupdf
X0, Y0, X1, Y1 = 69.57, 184.50, 443.76, 369.55; S = 732.0 / (X1 - X0); Z = 6.0; PX, PY = 12.0, 18.0
doc = pymupdf.open(sys.argv[1]); pg = doc[11]
pix = pg.get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=pymupdf.Rect(X0 - PX, Y0 - PY, X1 + PX, Y1 + PY)); pix.save(sys.argv[2])
from PIL import Image
Image.new('RGB', (pix.width, pix.height), 'white').save(sys.argv[3])
print('scale %.5f origin %.1f,%.1f size %dx%d' % (Z / S, PX * Z, PY * Z, pix.width, pix.height))
