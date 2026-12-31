"""Draw a 10 mm panel grid over an orthographic top image and crop a region (for reading positions by eye).
usage: python3 -I tools/photo_grid.py <image> <px_per_mm> <ox,oy> <out.png> <x0 y0 x1 y1 mm> [zoom]"""
import sys, math
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); S = float(a[1]); OX, OY = map(float, a[2].split(',')); out = a[3]
x0, y0, x1, y1 = map(float, a[4:8]); z = float(a[8]) if len(a) > 8 else 2.0
im = im.crop((int(OX + x0 * S), int(OY + y0 * S), int(OX + x1 * S), int(OY + y1 * S)))
im = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS); dr = ImageDraw.Draw(im); k = S * z
for gx in range(int(math.ceil(x0 / 5) * 5), int(x1) + 1, 5):
    X = (gx - x0) * k; dr.line([(X, 0), (X, im.height)], fill=(255, 0, 0) if gx % 50 == 0 else ((255, 120, 120) if gx % 10 == 0 else (120, 60, 60)), width=1)
    if gx % 10 == 0: dr.text((X + 2, 2), str(gx), fill=(255, 80, 80))
for gy in range(int(math.ceil(y0 / 5) * 5), int(y1) + 1, 5):
    Y = (gy - y0) * k; dr.line([(0, Y), (im.width, Y)], fill=(0, 120, 255) if gy % 50 == 0 else ((120, 160, 255) if gy % 10 == 0 else (60, 60, 120)), width=1)
    if gy % 10 == 0: dr.text((2, Y + 2), str(gy), fill=(120, 170, 255))
im.save(out); print(out, im.size)
