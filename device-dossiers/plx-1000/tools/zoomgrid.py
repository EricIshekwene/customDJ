"""Crop a region of a (downscaled) reference image, enlarge it and draw a labelled grid in that image's px (for reading points by eye).
usage: python3 -I tools/zoomgrid.py <image> <x0> <y0> <x1> <y1> <zoom> <step> <out>"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); x0, y0, x1, y1, z, st = map(float, a[1:7]); out = a[7]
c = im.crop((int(x0), int(y0), int(x1), int(y1))).resize((int((x1 - x0) * z), int((y1 - y0) * z)), Image.LANCZOS); d = ImageDraw.Draw(c)
x = (int(x0 // st) + 1) * st
while x < x1: X = (x - x0) * z; d.line([(X, 0), (X, c.height)], fill=(255, 60, 60), width=1); d.text((X + 2, 2), str(int(x)), fill=(255, 60, 60)); x += st
y = (int(y0 // st) + 1) * st
while y < y1: Y = (y - y0) * z; d.line([(0, Y), (c.width, Y)], fill=(60, 120, 255), width=1); d.text((2, Y + 2), str(int(y)), fill=(60, 120, 255)); y += st
c.save(out)
