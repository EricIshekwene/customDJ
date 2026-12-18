"""Crop an image region, enlarge it and draw a labelled pixel grid, for reading point coordinates by eye.

usage: python3 -I pick_grid.py <image> x0 y0 x1 y1 <out.png> [step=10] [scale=4]
Grid labels are in the image's own pixel coordinates."""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); x0, y0, x1, y1 = map(int, sys.argv[2:6]); out = sys.argv[6]
st = int(sys.argv[7]) if len(sys.argv) > 7 else 10; k = int(sys.argv[8]) if len(sys.argv) > 8 else 4
c = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * k, (y1 - y0) * k), Image.NEAREST); d = ImageDraw.Draw(c)
for x in range((x0 // st) * st, x1 + 1, st):
    if x < x0: continue
    X = (x - x0) * k; d.line([(X, 0), (X, c.height)], fill=(255, 0, 255) if x % (st * 5) == 0 else (0, 160, 255), width=1)
    if x % (st * 5) == 0: d.text((X + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // st) * st, y1 + 1, st):
    if y < y0: continue
    Y = (y - y0) * k; d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255) if y % (st * 5) == 0 else (0, 160, 255), width=1)
    if y % (st * 5) == 0: d.text((2, Y + 2), str(y), fill=(255, 255, 0))
c.save(out)
