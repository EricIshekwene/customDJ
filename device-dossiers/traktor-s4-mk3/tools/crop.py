"""Crop regions of an image (full res, optional zoom) into one sheet with a pixel grid.
usage: python3 -I crop.py <img> <out.jpg> <zoom> x0,y0,x1,y1 [x0,y0,x1,y1 ...]  (grid every 10 px, labels every 50)"""
import sys
from PIL import Image, ImageDraw
src, out, z = sys.argv[1], sys.argv[2], float(sys.argv[3]); boxes = [list(map(int, b.split(','))) for b in sys.argv[4:]]
im = Image.open(src)
if im.mode != 'RGB':
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im.convert('RGBA')); im = bg.convert('RGB')
tiles = []
for b in boxes:
    c = im.crop(b).resize((round((b[2] - b[0]) * z), round((b[3] - b[1]) * z)), Image.NEAREST if z >= 3 else Image.LANCZOS); d = ImageDraw.Draw(c)
    step = 10 if (b[2]-b[0]) <= 200 else 50
    for x in range((b[0] // step + 1) * step, b[2], step):
        X = (x - b[0]) * z; d.line([(X, 0), (X, 6 if x % (step*5) else 14)], fill=(255, 0, 0)); 
        if x % (step*5) == 0: d.text((X + 2, 14), str(x), fill=(255, 0, 0))
    for y in range((b[1] // step + 1) * step, b[3], step):
        Y = (y - b[1]) * z; d.line([(0, Y), (6 if y % (step*5) else 14, Y)], fill=(255, 0, 0))
        if y % (step*5) == 0: d.text((16, Y - 5), str(y), fill=(255, 0, 0))
    tiles.append(c)
W = sum(t.width for t in tiles) + 8 * (len(tiles) - 1); H = max(t.height for t in tiles)
S = Image.new('RGB', (W, H), (0, 160, 0)); x = 0
for t in tiles: S.paste(t, (x, 0)); x += t.width + 8
S.save(out, quality=90); print(S.size)
