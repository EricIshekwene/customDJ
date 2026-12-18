"""Crop the clean page-28 render (clean_render.py, 10 px/mm, origin -5,-62 mm) to a panel-mm box with a 10 mm grid.
usage: python3 -I clean_crop.py <clean10.png> <x0> <y0> <x1> <y1> <out.png> [scale=1.0]"""
import sys, math
from PIL import Image, ImageDraw
src, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
k = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
S = 10.0; OX, OY = -5.0, -62.0
im = Image.open(src).convert('RGB').crop((round((x0 - OX) * S), round((y0 - OY) * S), round((x1 - OX) * S), round((y1 - OY) * S)))
if k != 1.0: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
dr = ImageDraw.Draw(im, 'RGBA'); s = S * k
for gx in range(int(math.ceil(x0 / 5)) * 5, int(x1) + 1, 5):
    a = (gx - x0) * s; dr.line([(a, 0), (a, im.height)], fill=(0, 140, 255, 60 if gx % 10 else 140), width=1)
    if gx % 10 == 0: dr.text((a + 2, 2), str(gx), fill=(0, 90, 255, 255))
for gy in range(int(math.ceil(y0 / 5)) * 5, int(y1) + 1, 5):
    a = (gy - y0) * s; dr.line([(0, a), (im.width, a)], fill=(0, 140, 255, 60 if gy % 10 else 140), width=1)
    if gy % 10 == 0: dr.text((2, a + 2), str(gy), fill=(0, 90, 255, 255))
im.save(out); print(out, im.size)
