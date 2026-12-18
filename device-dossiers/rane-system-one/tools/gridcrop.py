"""Crop a clean page render (mm frame) and draw a labelled mm grid. usage:
python3 -I gridcrop.py <clean.png> <origin_px x,y> <px_per_mm> <x0,y0,x1,y1 mm> <out.jpg> [step_mm=5] [scale=1.0]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); ox, oy = map(float, sys.argv[2].split(',')); k = float(sys.argv[3])
x0, y0, x1, y1 = map(float, sys.argv[4].split(',')); out = sys.argv[5]; st = float(sys.argv[6]) if len(sys.argv) > 6 else 5; sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
c = im.crop((int(ox + x0 * k), int(oy + y0 * k), int(ox + x1 * k), int(oy + y1 * k)))
if sc != 1.0: c = c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS)
kk = k * sc; dr = ImageDraw.Draw(c, 'RGBA')
import math
v = math.ceil(x0 / st) * st
while v <= x1:
    X = (v - x0) * kk; major = abs(v / (st * 2) - round(v / (st * 2))) < 1e-6
    dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0, 110) if major else (0, 120, 255, 70)); 
    if major: dr.text((X + 2, 2), '%g' % v, fill=(255, 0, 0, 255))
    v += st
v = math.ceil(y0 / st) * st
while v <= y1:
    Y = (v - y0) * kk; major = abs(v / (st * 2) - round(v / (st * 2))) < 1e-6
    dr.line([(0, Y), (c.width, Y)], fill=(255, 0, 0, 110) if major else (0, 120, 255, 70))
    if major: dr.text((2, Y + 2), '%g' % v, fill=(255, 0, 0, 255))
    v += st
c.save(out, quality=88); print(out, c.size)
