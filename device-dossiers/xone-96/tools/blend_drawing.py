"""Blend the W&D vector top view (drawn red) over a straight top image scaled to it (private check image).
usage: python3 -I tools/blend_drawing.py <image> <origin_x,origin_y px of rear-left corner> <px_per_mm> <out.jpg> [crop x0,y0,x1,y1 mm]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wd_common import *
import pymupdf, numpy as np
from PIL import Image
a = sys.argv[1:]; ox, oy = map(float, a[1].split(',')); ppm = float(a[2]); out = a[3]
crop = list(map(float, a[4].split(','))) if len(a) > 4 else [-5, -12, 341, 400]
doc = pymupdf.open(os.path.join(ROOT, 'raw/manuals/XONE_96-WEIGHTS-AND-DIMS.pdf')); pg = doc[0]
zoom = ppm * K; x0, y0, x1, y1 = crop
clip = pymupdf.Rect(X0 + x0 / K, Y0 + y0 / K, X0 + x1 / K, Y0 + y1 / K)
pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
dw = np.asarray(Image.frombytes('RGB', (pix.width, pix.height), pix.samples).convert('L')).astype(float) / 255
ref = Image.open(a[0]).convert('RGB')
R = ref.crop((int(round(ox + x0 * ppm)), int(round(oy + y0 * ppm)), int(round(ox + x0 * ppm)) + pix.width, int(round(oy + y0 * ppm)) + pix.height))
r = np.asarray(R).astype(float)
r = r * 0.55 + 255 * 0.45
ink = (1 - dw)[..., None]
o = r * (1 - ink) + np.array([255, 0, 0]) * ink
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(out, quality=90); print(out, pix.width, pix.height)
