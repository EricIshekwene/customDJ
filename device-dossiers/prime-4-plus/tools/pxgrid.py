"""Crop an image region and draw a pixel grid with labels (for reading point positions by eye).
usage: python3 -I pxgrid.py <image> <x0> <y0> <x1> <y1> <out.png> [step=50] [scale=2]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); x0, y0, x1, y1 = map(int, sys.argv[2:6]); out = sys.argv[6]
step = int(sys.argv[7]) if len(sys.argv) > 7 else 50; k = float(sys.argv[8]) if len(sys.argv) > 8 else 2
c = im.crop((x0, y0, x1, y1)).resize((round((x1 - x0) * k), round((y1 - y0) * k)), Image.LANCZOS); dr = ImageDraw.Draw(c, 'RGBA')
for gx in range((x0 // step + 1) * step, x1, step): X = (gx - x0) * k; dr.line([(X, 0), (X, c.height)], fill=(0, 220, 255, 120)); dr.text((X + 2, 2), str(gx), fill=(255, 230, 0, 255))
for gy in range((y0 // step + 1) * step, y1, step): Y = (gy - y0) * k; dr.line([(0, Y), (c.width, Y)], fill=(0, 220, 255, 120)); dr.text((2, Y + 2), str(gy), fill=(255, 230, 0, 255))
c.save(out); print(out, c.size)
