"""Crop and scale a region: python3 -I crop.py <img> <out> x0 y0 x1 y1 [scale] [grid_px]  (grid_px draws a labelled px grid)."""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); x0, y0, x1, y1 = map(int, a[2:6]); s = float(a[6]) if len(a) > 6 else 1.0
c = im.crop((x0, y0, x1, y1)); c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
if len(a) > 7:
    g = int(a[7]); d = ImageDraw.Draw(c)
    for gx in range((x0 // g + 1) * g, x1, g):
        X = (gx - x0) * s; d.line([(X, 0), (X, c.height)], fill=(255, 0, 255), width=1); d.text((X + 2, 2), str(gx), fill=(255, 255, 0))
    for gy in range((y0 // g + 1) * g, y1, g):
        Y = (gy - y0) * s; d.line([(0, Y), (c.width, Y)], fill=(255, 0, 255), width=1); d.text((2, Y + 2), str(gy), fill=(255, 255, 0))
c.save(a[1], quality=90)
