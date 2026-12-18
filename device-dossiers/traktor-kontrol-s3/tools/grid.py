"""Crop a top image in panel mm with a mm grid.
usage: python3 -I grid.py img x0px y0px x1px y1px Wmm Dmm  mmx0 mmy0 mmx1 mmy1 scale out.png
(x0px..y1px = the top face corners in the image; the image is assumed orthographic and axis aligned)"""
import sys
from PIL import Image, ImageDraw
a = sys.argv
img = Image.open(a[1]).convert('RGB'); X0, Y0, X1, Y1 = map(float, a[2:6]); W, D = float(a[6]), float(a[7])
mx0, my0, mx1, my1 = map(float, a[8:12]); S = float(a[12]); out = a[13]
sx, sy = (X1 - X0) / W, (Y1 - Y0) / D
box = (X0 + mx0 * sx, Y0 + my0 * sy, X0 + mx1 * sx, Y0 + my1 * sy)
crop = img.crop(tuple(int(round(v)) for v in box))
k = S / sx  # output px per image px  (S = output px per mm)
crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
d = ImageDraw.Draw(crop)
ox = (int(round(box[0])) - box[0]) * k; oy = (int(round(box[1])) - box[1]) * k
def px(xm): return (xm - mx0) * S - ox
def py(ym): return (ym - my0) * S - oy
import math
for xm in range(int(math.ceil(mx0)), int(mx1) + 1):
    if xm % 5: continue
    c = (255, 0, 0) if xm % 10 == 0 else (255, 160, 0)
    d.line([(px(xm), 0), (px(xm), crop.height)], fill=c, width=1)
    if xm % 10 == 0: d.text((px(xm) + 2, 2), str(xm), fill=(255, 255, 0))
for ym in range(int(math.ceil(my0)), int(my1) + 1):
    if ym % 5: continue
    c = (255, 0, 0) if ym % 10 == 0 else (255, 160, 0)
    d.line([(0, py(ym)), (crop.width, py(ym))], fill=c, width=1)
    if ym % 10 == 0: d.text((2, py(ym) + 2), str(ym), fill=(255, 255, 0))
crop.save(out); print(out, crop.size)
