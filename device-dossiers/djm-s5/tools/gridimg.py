"""Draw a pixel grid (labels in source px) over an image region and save a scaled copy, to read point positions.
usage: python3 -I tools/gridimg.py <image> <out.png> x0 y0 x1 y1 [out_w=1400] [step=50]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0])
if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
im = im.convert('RGB'); x0, y0, x1, y1 = map(int, a[2:6]); ow = int(a[6]) if len(a) > 6 else 1400; st = int(a[7]) if len(a) > 7 else 50
c = im.crop((x0, y0, x1, y1)); k = ow / c.width; c = c.resize((ow, int(c.height * k)), Image.LANCZOS); dr = ImageDraw.Draw(c)
for g in range((x0 // st + 1) * st, x1, st):
    px = (g - x0) * k; dr.line([(px, 0), (px, c.height)], fill=(0, 200, 255) if g % (st * 2) else (255, 0, 255), width=1); dr.text((px + 2, 2), str(g), fill=(0, 120, 255))
for g in range((y0 // st + 1) * st, y1, st):
    py = (g - y0) * k; dr.line([(0, py), (c.width, py)], fill=(0, 200, 255) if g % (st * 2) else (255, 0, 255), width=1); dr.text((2, py + 2), str(g), fill=(0, 120, 255))
c.save(a[1]); print(a[1], c.size)
