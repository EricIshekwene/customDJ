"""Crop an image region, enlarge it and draw a pixel grid with labels (for reading point positions).
usage: python3 -I tools/grid.py <image> x0 y0 x1 y1 <out.png> [scale=4] [step=10]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv; im = Image.open(a[1]).convert('RGB'); x0, y0, x1, y1 = map(int, a[2:6]); out = a[6]
s = float(a[7]) if len(a) > 7 else 4.0; st = int(a[8]) if len(a) > 8 else 10
c = im.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * s), int((y1 - y0) * s)), Image.LANCZOS); dr = ImageDraw.Draw(c)
for x in range((x0 // st + 1) * st, x1, st):
    X = (x - x0) * s; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if x % (st * 5) == 0 else (0, 200, 255)); dr.text((X + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // st + 1) * st, y1, st):
    Y = (y - y0) * s; dr.line([(0, Y), (c.width, Y)], fill=(255, 0, 0) if y % (st * 5) == 0 else (0, 200, 255)); dr.text((2, Y + 2), str(y), fill=(255, 255, 0))
c.save(out); print(out, c.size)
