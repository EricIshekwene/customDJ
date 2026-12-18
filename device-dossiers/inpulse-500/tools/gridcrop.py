"""Crop of the Serato top render with a mm grid (similarity scale, width = 542 mm): gridcrop.py x0 y0 x1 y1 (mm) zoom out.png [step]"""
import sys
from PIL import Image, ImageDraw
K, OX, OY = 1599.5 / 542.0, 101.5, 174.5
x0, y0, x1, y1, z = map(float, sys.argv[1:6]); out = sys.argv[6]; step = float(sys.argv[7]) if len(sys.argv) > 7 else 5
im = Image.open('raw/diagrams/serato_top-down-flat-xl.jpg').convert('RGB')
c = im.crop((int(OX + x0 * K), int(OY + y0 * K), int(OX + x1 * K), int(OY + y1 * K))); c = c.resize((int(c.width * z), int(c.height * z)), Image.LANCZOS)
dr = ImageDraw.Draw(c); px0, py0 = int(OX + x0 * K), int(OY + y0 * K)
P = lambda x, y: ((OX + x * K - px0) * z, (OY + y * K - py0) * z)
import math
v = math.ceil(x0 / step) * step
while v <= x1:
    a = P(v, y0); dr.line([a, P(v, y1)], fill=(255, 0, 255) if v % 10 == 0 else (0, 160, 255), width=1); dr.text((a[0] + 2, 2), f'{v:g}', fill=(255, 255, 0)); v += step
v = math.ceil(y0 / step) * step
while v <= y1:
    a = P(x0, v); dr.line([a, P(x1, v)], fill=(255, 0, 255) if v % 10 == 0 else (0, 160, 255), width=1); dr.text((2, a[1] + 1), f'{v:g}', fill=(255, 255, 0)); v += step
c.save(out); print(c.size)
