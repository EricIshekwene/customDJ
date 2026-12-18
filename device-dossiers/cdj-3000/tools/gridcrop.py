"""Crop a mm box out of a scaled drawing or orthographic render and draw a mm grid with labels (private work view).
usage: python3 -I gridcrop.py <image> <px_per_mm> <origin_x_px,origin_y_px> <x0,y0,x1,y1 mm> <step_mm> <out.png> [zoom]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); k = float(sys.argv[2]); ox, oy = map(float, sys.argv[3].split(','))
x0, y0, x1, y1 = map(float, sys.argv[4].split(',')); st = float(sys.argv[5]); out = sys.argv[6]; z = float(sys.argv[7]) if len(sys.argv) > 7 else 1
c = im.crop((round(ox + x0 * k), round(oy + y0 * k), round(ox + x1 * k), round(oy + y1 * k)))
c = c.resize((round(c.width * z), round(c.height * z)), Image.LANCZOS); dr = ImageDraw.Draw(c); kz = k * z
import math
v = math.ceil(x0 / st) * st
while v <= x1:
    px = (v - x0) * kz; major = abs(v / (st * 5) - round(v / (st * 5))) < 1e-6
    dr.line([(px, 0), (px, c.height)], fill=(255, 0, 0) if major else (255, 150, 150), width=1); dr.text((px + 2, 2), f'{v:g}', fill=(200, 0, 0)); v += st
v = math.ceil(y0 / st) * st
while v <= y1:
    py = (v - y0) * kz; major = abs(v / (st * 5) - round(v / (st * 5))) < 1e-6
    dr.line([(0, py), (c.width, py)], fill=(0, 0, 255) if major else (150, 150, 255), width=1); dr.text((2, py + 2), f'{v:g}', fill=(0, 0, 200)); v += st
c.save(out); print('wrote', out, c.size)
