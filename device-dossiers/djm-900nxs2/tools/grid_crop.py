"""Crop a region of an image at a given scale and draw a labelled source-pixel grid (for reading point positions).
usage: python3 -I grid_crop.py <image> <out.jpg> x0 y0 x1 y1 scale step"""
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]; x0, y0, x1, y1 = map(int, sys.argv[3:7]); sc = float(sys.argv[7]); st = int(sys.argv[8])
im = Image.open(src)
if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
c = im.convert('RGB').crop((x0, y0, x1, y1)); c = c.resize((int(c.width * sc), int(c.height * sc))); d = ImageDraw.Draw(c)
for x in range((x0 // st + 1) * st, x1, st):
    p = (x - x0) * sc; big = x % (st * 5) == 0; d.line([(p, 0), (p, c.height)], fill=(255, 50, 50) if big else (0, 160, 255), width=1)
    if big: d.text((p + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // st + 1) * st, y1, st):
    p = (y - y0) * sc; big = y % (st * 5) == 0; d.line([(0, p), (c.width, p)], fill=(255, 50, 50) if big else (0, 160, 255), width=1)
    if big: d.text((2, p + 2), str(y), fill=(255, 255, 0))
c.save(out, quality=92)
