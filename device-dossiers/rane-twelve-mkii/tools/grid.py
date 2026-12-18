"""Draw a labelled pixel grid on an image (for reading point coordinates by eye).
usage: python3 -I grid.py <image> <out.jpg> [step=100] [crop x0,y0,x1,y1] [scale=1]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); step = int(a[2]) if len(a) > 2 else 100
x0, y0, x1, y1 = map(int, a[3].split(',')) if len(a) > 3 else (0, 0, im.width, im.height); sc = float(a[4]) if len(a) > 4 else 1.0
im = im.crop((x0, y0, x1, y1)); dr = ImageDraw.Draw(im)
for x in range((x0 // step + 1) * step, x1, step): dr.line([(x - x0, 0), (x - x0, im.height)], fill=(255, 0, 0) if x % (step * 5) == 0 else (255, 150, 0), width=1); dr.text((x - x0 + 2, 2), str(x), fill=(255, 0, 0))
for y in range((y0 // step + 1) * step, y1, step): dr.line([(0, y - y0), (im.width, y - y0)], fill=(255, 0, 0) if y % (step * 5) == 0 else (255, 150, 0), width=1); dr.text((2, y - y0 + 2), str(y), fill=(255, 0, 0))
if sc != 1.0: im = im.resize((round(im.width * sc), round(im.height * sc)))
im.save(a[1])
