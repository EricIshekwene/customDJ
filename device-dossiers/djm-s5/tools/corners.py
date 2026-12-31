"""Crop 4 regions of an image around estimated corner points, enlarge, draw a 10 px grid with labels; combine into one sheet.
usage: python3 -I tools/corners.py <image> <out.png> x,y x,y x,y x,y [half=60] [zoom=3]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; im = Image.open(a[0]).convert('RGB'); out = a[1]; pts = [tuple(map(float, s.split(','))) for s in a[2:6]]
half = int(a[6]) if len(a) > 6 else 60; z = int(a[7]) if len(a) > 7 else 3
tiles = []
for (x, y) in pts:
    x0, y0 = int(x - half), int(y - half); t = im.crop((x0, y0, x0 + 2 * half, y0 + 2 * half)).resize((2 * half * z, 2 * half * z), Image.NEAREST); dr = ImageDraw.Draw(t)
    for g in range((x0 // 10 + 1) * 10, x0 + 2 * half, 10):
        px = (g - x0) * z; dr.line([(px, 0), (px, t.height)], fill=(0, 200, 255) if g % 50 else (255, 0, 255)); dr.text((px + 2, 2), str(g), fill=(255, 255, 0))
    for g in range((y0 // 10 + 1) * 10, y0 + 2 * half, 10):
        py = (g - y0) * z; dr.line([(0, py), (t.width, py)], fill=(0, 200, 255) if g % 50 else (255, 0, 255)); dr.text((2, py + 2), str(g), fill=(255, 255, 0))
    tiles.append(t)
S = Image.new('RGB', (tiles[0].width * 2 + 10, tiles[0].height * 2 + 10), 'white')
for i, t in enumerate(tiles): S.paste(t, ((i % 2) * (t.width + 10), (i // 2) * (t.height + 10)))
S.save(out); print(out, S.size)
