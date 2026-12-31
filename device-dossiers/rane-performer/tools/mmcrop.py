"""Crop a page raster in module mm with a mm grid (minor 1 mm, labelled every 10 mm).
usage: python3 -I mmcrop.py <raster.png> <out.png> <dpi> <clip_x0_pt> <clip_y0_pt> <origin_x_pt> <origin_y_pt> <mm_per_pt> x0 y0 x1 y1 [zoom]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); out = a[1]; dpi, cx0, cy0, ox, oy, s = map(float, a[2:8]); X0, Y0, X1, Y1 = map(float, a[8:12])
z = float(a[12]) if len(a) > 12 else 1.0; k = dpi / 72.0
P = lambda xm, ym: ((xm / s + ox - cx0) * k, (ym / s + oy - cy0) * k)
p0, p1 = P(X0, Y0), P(X1, Y1); c = im.crop((int(p0[0]), int(p0[1]), int(p1[0]), int(p1[1])))
c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
for xm in range(int(X0) + 1, int(X1) + 1):
    X = (P(xm, 0)[0] - int(p0[0])) * z; major = xm % 10 == 0; minor5 = xm % 5 == 0
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if major else ((0, 170, 0) if minor5 else (170, 210, 255)), width=1)
    if major: d.text((X + 2, 2), str(xm), fill=(255, 0, 0))
for ym in range(int(Y0) + 1, int(Y1) + 1):
    Y = (P(0, ym)[1] - int(p0[1])) * z; major = ym % 10 == 0; minor5 = ym % 5 == 0
    d.line([(0, Y), (c.width, Y)], fill=(255, 0, 0) if major else ((0, 170, 0) if minor5 else (170, 210, 255)), width=1)
    if major: d.text((2, Y + 2), str(ym), fill=(255, 0, 0))
c.save(out); print(c.size)
