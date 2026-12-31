"""Resample the manual drawing (p.6) and top photos into the panel mm frame (4 px per mm) so they can be compared.
usage: python3 -I mm_images.py <device dir> <out dir>"""
import sys, json, os
import numpy as np, pymupdf
from PIL import Image
dev, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
S = 4.0  # px per mm
W, D = 368.0, 413.0
# drawing: body outer edge lines in pt
X0, X1, Y0, Y1 = 204.093, 361.133, 200.213, 375.214
K = 368.0 / (X1 - X0)
doc = pymupdf.open(os.path.join(dev, 'raw/manuals/twelve-mkii-user-guide-v1.1.pdf'))
dpi = S * K * 72 / 1.0  # px per pt = S*K
pix = doc[5].get_pixmap(matrix=pymupdf.Matrix(S * K, S * K), clip=pymupdf.Rect(X0, Y0, X0 + W / K + 1, Y0 + D / K + 1))
im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); im.save(os.path.join(out, 'drawing-mm.png'))
print('drawing', im.size, 'depth of drawn body', (Y1 - Y0) * K, 'mm')
def photo(name, f, bbox, depth=None):
    a = Image.open(os.path.join(dev, f)).convert('RGB')
    x0, y0, x1, y1 = bbox; sx = (x1 - x0) / W; sy = sx if depth is None else (y1 - y0) / depth
    b = a.transform((int(W * S), int(D * S)), Image.AFFINE, (sx / S, 0, x0, 0, sy / S, y0), resample=Image.BICUBIC, fillcolor=(255, 255, 255))
    b.save(os.path.join(out, name)); print(name, 'px/mm', sx, 'depth at that scale', (y1 - y0) / sx)
photo('zz-mm.png', 'raw/photos-retailer/zzounds-top-down-HiRes-2239.jpg', (5, 4, 2238, 2497))
photo('press-mm.png', 'raw/photos-official/press-top-down-via-crossfader-3000.jpg', (828, 187, 2222, 1744))
photo('gc-mm.png', 'raw/photos-retailer/guitarcenter-L77468-00-2000.jpg', (111, 5, 1891, 1995))
