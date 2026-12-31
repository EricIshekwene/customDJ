"""Overlay the p5 vector drawing (lines in magenta) on an orthographic top image. usage: python3 -I tools/draw_over.py img x0px y0px pxpermm out.jpg [crop x0 y0 x1 y1]"""
import sys, pymupdf, numpy as np
from PIL import Image
img = Image.open(sys.argv[1]).convert('RGB'); x0, y0, k = map(float, sys.argv[2:5]); out = sys.argv[5]
K = 244.09 / 287.4; dpi = k * K * 72
doc = pymupdf.open('raw/manuals/Scratch_-_User_Guide_-_v1.2.pdf'); pg = doc[4]
pix = pg.get_pixmap(matrix=pymupdf.Matrix(dpi / 72, dpi / 72), clip=pymupdf.Rect(54.24, 114.6, 341.64, 475.14))
dr = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
a = np.asarray(img).copy(); m = np.asarray(dr.convert('L')) < 128
H, W = m.shape; ox, oy = int(round(x0)), int(round(y0))
sub = a[oy:oy + H, ox:ox + W]; mm = m[:sub.shape[0], :sub.shape[1]]
sub[mm] = (255, 0, 255)
o = Image.fromarray(a)
if len(sys.argv) > 9: o = o.crop(tuple(map(int, sys.argv[6:10])))
o.save(out, quality=88); print(out, dpi)
