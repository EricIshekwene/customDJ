"""View an image region scaled to a width, with a grid labelled in ORIGINAL pixel coordinates.
usage: python3 -I gridview.py <img> <out.jpg> <out_width> <step_px> [x0,y0,x1,y1] [marks.json: [[x,y,label],...]]"""
import sys, json
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0])
if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
im = im.convert('RGB'); W = int(a[2]); step = float(a[3])
box = list(map(float, a[4].split(','))) if len(a) > 4 and a[4] != '-' else [0, 0, im.width, im.height]
marks = json.load(open(a[5])) if len(a) > 5 else []
c = im.crop(tuple(int(v) for v in box)); s = W / c.width; c = c.resize((W, round(c.height * s)), Image.LANCZOS); d = ImageDraw.Draw(c)
import math
v = math.ceil(box[0] / step) * step
while v < box[2]:
    X = (v - box[0]) * s; d.line([(X, 0), (X, c.height)], fill=(255, 80, 0), width=1); d.text((X + 2, 2), '%g' % v, fill=(255, 255, 0)); v += step
v = math.ceil(box[1] / step) * step
while v < box[3]:
    Y = (v - box[1]) * s; d.line([(0, Y), (c.width, Y)], fill=(255, 80, 0), width=1); d.text((2, Y + 2), '%g' % v, fill=(255, 255, 0)); v += step
for m in marks:
    X, Y = (m[0] - box[0]) * s, (m[1] - box[1]) * s; d.ellipse([X - 4, Y - 4, X + 4, Y + 4], outline=(0, 255, 255), width=2)
    if len(m) > 2: d.text((X + 5, Y + 5), str(m[2]), fill=(0, 255, 255))
c.save(a[1], quality=90); print(c.size, 'scale', round(s, 4))
