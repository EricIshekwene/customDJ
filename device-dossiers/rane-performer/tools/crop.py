"""Crop a region of an image, scale it up and draw a pixel grid (for reading positions by eye).
usage: python3 -I crop.py <img> <out.png> x0 y0 x1 y1 [scale] [grid_px]"""
import sys
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); x0, y0, x1, y1 = map(int, a[2:6])
k = float(a[6]) if len(a) > 6 else 2.0; g = int(a[7]) if len(a) > 7 else 10
c = im.crop((x0, y0, x1, y1)).resize((round((x1 - x0) * k), round((y1 - y0) * k)), Image.NEAREST if k >= 3 else Image.LANCZOS)
d = ImageDraw.Draw(c)
for x in range((x0 // g + 1) * g, x1, g):
    X = (x - x0) * k; d.line([(X, 0), (X, c.height)], fill=(255, 0, 255) if x % (g * 5) == 0 else (0, 160, 255), width=1)
    if x % (g * 5) == 0: d.text((X + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // g + 1) * g, y1, g):
    Y = (y - y0) * k; d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255) if y % (g * 5) == 0 else (0, 160, 255), width=1)
    if y % (g * 5) == 0: d.text((2, Y + 2), str(y), fill=(255, 255, 0))
c.save(a[1]); print(c.size)
