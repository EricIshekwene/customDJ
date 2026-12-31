"""Crop a region of a top image (panel mm) and draw a mm grid on it for reading positions.
usage: python3 -I grid.py <image> <px_per_mm> <ox,oy> <x0,y0,x1,y1 mm> <out.png> [out_px_per_mm=12] [major=10] [minor=1]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(','))
x0, y0, x1, y1 = map(float, sys.argv[4].split(',')); out = sys.argv[5]
s = float(sys.argv[6]) if len(sys.argv) > 6 else 12; maj = float(sys.argv[7]) if len(sys.argv) > 7 else 10; mi = float(sys.argv[8]) if len(sys.argv) > 8 else 1
c = im.crop((round(ox + x0 * k), round(oy + y0 * k), round(ox + x1 * k), round(oy + y1 * k))).resize((round((x1 - x0) * s), round((y1 - y0) * s)), Image.LANCZOS)
d = ImageDraw.Draw(c, 'RGBA')
import math
v = math.ceil(x0 / mi) * mi
while v <= x1:
    X = (v - x0) * s; m = abs(v / maj - round(v / maj)) < 1e-6
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 255, 200) if m else (0, 255, 255, 70), width=1)
    if m: d.text((X + 2, 2), f'{v:g}', fill=(255, 255, 0, 255))
    v += mi
v = math.ceil(y0 / mi) * mi
while v <= y1:
    Y = (v - y0) * s; m = abs(v / maj - round(v / maj)) < 1e-6
    d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255, 200) if m else (0, 255, 255, 70), width=1)
    if m: d.text((2, Y + 2), f'{v:g}', fill=(255, 255, 0, 255))
    v += mi
c.save(out)
