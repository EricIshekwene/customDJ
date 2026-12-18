"""Crop an image and draw a labelled pixel grid in the ORIGINAL image's px (for picking camera points).
usage: python3 -I pxgrid.py <img> <x0,y0,x1,y1> <step_px> <out_w> <out.jpg>"""
import sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
im = Image.open(sys.argv[1]).convert('RGB'); x0, y0, x1, y1 = map(int, sys.argv[2].split(',')); st = int(sys.argv[3]); ow = int(sys.argv[4])
c = im.crop((x0, y0, x1, y1)); s = ow / c.width; c = c.resize((ow, int(c.height * s)), Image.LANCZOS); dr = ImageDraw.Draw(c, 'RGBA')
v = (x0 // st + 1) * st
while v < x1:
    X = (v - x0) * s; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0, 150) if v % (st * 5) == 0 else (0, 160, 255, 110)); dr.text((X + 2, 2), str(v), fill=(255, 0, 0)); v += st
v = (y0 // st + 1) * st
while v < y1:
    Y = (v - y0) * s; dr.line([(0, Y), (c.width, Y)], fill=(255, 0, 0, 150) if v % (st * 5) == 0 else (0, 160, 255, 110)); dr.text((2, Y + 2), str(v), fill=(255, 0, 0)); v += st
c.save(sys.argv[5]); print(sys.argv[5], c.size)
