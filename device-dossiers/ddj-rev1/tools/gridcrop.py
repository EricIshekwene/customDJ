"""Crop a region of an image, upscale it and draw a labelled pixel grid (for picking camera points by eye).
usage: python3 -I gridcrop.py <image> <out.png> x0 y0 x1 y1 [step] [zoom]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
x0, y0, x1, y1 = map(int, a[2:6]); st = int(a[6]) if len(a) > 6 else 20; z = float(a[7]) if len(a) > 7 else 2.0
c = im.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS); dr = ImageDraw.Draw(c)
for x in range((x0 // st + 1) * st, x1, st):
    X = (x - x0) * z; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 255) if x % (st * 5) == 0 else (0, 200, 255), width=1); dr.text((X + 2, 2), str(x), fill=(255, 0, 0))
for y in range((y0 // st + 1) * st, y1, st):
    Y = (y - y0) * z; dr.line([(0, Y), (c.width, Y)], fill=(255, 0, 255) if y % (st * 5) == 0 else (0, 200, 255), width=1); dr.text((2, Y + 2), str(y), fill=(255, 0, 0))
c.save(a[1])
