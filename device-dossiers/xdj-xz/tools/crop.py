"""Crop an image around a point and draw a labelled pixel grid (full-resolution coordinates), to read point positions.
usage: python3 -I crop.py <image> <cx> <cy> <half_w> <half_h> <out.png> [grid_px] [zoom]"""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); cx, cy, hw, hh = map(float, sys.argv[2:6]); out = sys.argv[6]
g = int(sys.argv[7]) if len(sys.argv) > 7 else 20; z = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
x0, y0 = int(cx - hw), int(cy - hh); c = im.crop((x0, y0, int(cx + hw), int(cy + hh)))
c = c.resize((int(c.size[0] * z), int(c.size[1] * z)), Image.LANCZOS); dr = ImageDraw.Draw(c)
for gx in range((x0 // g + 1) * g, int(cx + hw), g):
    X = (gx - x0) * z; dr.line([(X, 0), (X, c.size[1])], fill=(0, 255, 255) if gx % (5 * g) == 0 else (0, 110, 110), width=1)
    if gx % (5 * g) == 0: dr.text((X + 2, 2), str(gx), fill=(255, 255, 0))
for gy in range((y0 // g + 1) * g, int(cy + hh), g):
    Y = (gy - y0) * z; dr.line([(0, Y), (c.size[0], Y)], fill=(0, 255, 255) if gy % (5 * g) == 0 else (0, 110, 110), width=1)
    if gy % (5 * g) == 0: dr.text((2, Y + 2), str(gy), fill=(255, 255, 0))
c.save(out); print(out, c.size)
