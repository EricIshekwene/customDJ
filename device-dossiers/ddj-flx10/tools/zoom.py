"""Zoomed crop of an image with a 10 px grid and labels, for reading pixel positions.
usage: python3 -I tools/zoom.py <image> <out.png> x0 y0 x1 y1 [zoom]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv; im = Image.open(a[1]).convert('RGB'); x0, y0, x1, y1 = map(int, a[3:7]); z = int(a[7]) if len(a) > 7 else 4
c = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.NEAREST); d = ImageDraw.Draw(c)
for x in range(x0 - x0 % 10 + 10, x1, 10):
    d.line([((x - x0) * z, 0), ((x - x0) * z, c.height)], fill=(255, 0, 255) if x % 50 == 0 else (0, 200, 255), width=1)
    if x % 50 == 0: d.text(((x - x0) * z + 2, 2), str(x), fill=(255, 255, 0))
for y in range(y0 - y0 % 10 + 10, y1, 10):
    d.line([(0, (y - y0) * z), (c.width, (y - y0) * z)], fill=(255, 0, 255) if y % 50 == 0 else (0, 200, 255), width=1)
    if y % 50 == 0: d.text((2, (y - y0) * z + 2), str(y), fill=(255, 255, 0))
c.save(a[2])
