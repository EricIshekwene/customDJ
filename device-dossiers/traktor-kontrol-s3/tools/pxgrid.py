"""Crops of an image with a pixel grid (every 10 px, labels every 50) to read point positions.
usage: python3 -I pxgrid.py img out.png scale x0,y0,x1,y1 [x0,y0,x1,y1 ...]   (crops stacked vertically)"""
import sys
from PIL import Image, ImageDraw
a = sys.argv; im = Image.open(a[1]).convert('RGB'); S = float(a[3]); tiles = []
for box in a[4:]:
    x0, y0, x1, y1 = map(int, box.split(',')); c = im.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * S), int((y1 - y0) * S)), Image.LANCZOS); dr = ImageDraw.Draw(c)
    for x in range((x0 // 10 + 1) * 10, x1, 10):
        X = (x - x0) * S; dr.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if x % 50 == 0 else (255, 160, 0), width=1)
        if x % 50 == 0: dr.text((X + 2, 2), str(x), fill=(255, 255, 0))
    for y in range((y0 // 10 + 1) * 10, y1, 10):
        Y = (y - y0) * S; dr.line([(0, Y), (c.width, Y)], fill=(255, 0, 0) if y % 50 == 0 else (255, 160, 0), width=1)
        if y % 50 == 0: dr.text((2, Y + 2), str(y), fill=(255, 255, 0))
    tiles.append(c)
W = max(t.width for t in tiles); out = Image.new('RGB', (W, sum(t.height + 6 for t in tiles)), 'white'); y = 0
for t in tiles: out.paste(t, (0, y)); y += t.height + 6
out.save(a[2]); print(a[2], out.size)
