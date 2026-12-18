"""Crop an image and draw a labelled pixel grid on it (private look-up helper for picking camera points).
usage: python3 -I grid.py <image> <out.jpg> x0 y0 x1 y1 [step] [scale]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); x0, y0, x1, y1 = map(int, sys.argv[3:7]); st = int(sys.argv[7]) if len(sys.argv) > 7 else 50
sc = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
c = im.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * sc), int((y1 - y0) * sc))); d = ImageDraw.Draw(c)
for x in range((x0 // st + 1) * st, x1, st):
    X = (x - x0) * sc; d.line([(X, 0), (X, c.height)], fill=(0, 255, 255) if x % (st * 2) == 0 else (0, 120, 160), width=1); d.text((X + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // st + 1) * st, y1, st):
    Y = (y - y0) * sc; d.line([(0, Y), (c.width, Y)], fill=(0, 255, 255) if y % (st * 2) == 0 else (0, 120, 160), width=1); d.text((2, Y + 2), str(y), fill=(255, 255, 0))
c.save(sys.argv[2], quality=90); print(sys.argv[2], c.size)
