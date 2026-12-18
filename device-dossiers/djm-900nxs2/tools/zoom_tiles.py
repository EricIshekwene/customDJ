"""Zoomed tiles with a labelled pixel grid, for reading point positions off a reference image.
usage: python3 -I zoom_tiles.py <image> <out.jpg> <half_px> <zoom> name:x,y [name:x,y ...]
Grid lines every 10 source px (red every 50); tile titles give the source px of the tile centre."""
import sys
from PIL import Image, ImageDraw
src, out, hp, zm = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
im = Image.open(src)
if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
im = im.convert('RGB'); tiles = []
for a in sys.argv[5:]:
    nm, xy = a.split(':'); x, y = map(int, xy.split(','))
    c = im.crop((x - hp, y - hp, x + hp, y + hp)).resize((2 * hp * zm, 2 * hp * zm), Image.NEAREST); d = ImageDraw.Draw(c)
    for v in range(-(hp // 10) * 10, hp + 1, 10):
        col = (255, 40, 40) if (x + v) % 50 == 0 else (0, 170, 255); p = (v + hp) * zm
        d.line([(p - (x % 10) * zm, 0), (p - (x % 10) * zm, 2 * hp * zm)], fill=col); d.line([(0, p - (y % 10) * zm), (2 * hp * zm, p - (y % 10) * zm)], fill=col)
    d.rectangle([0, 0, 2 * hp * zm, 16], fill=(0, 0, 0)); d.text((4, 2), f'{nm} centre {x},{y}; grid 10px (red: multiples of 50)', fill=(255, 255, 0)); tiles.append(c)
n = len(tiles); cols = min(3, n); rows = (n + cols - 1) // cols; T = 2 * hp * zm
o = Image.new('RGB', (cols * T + (cols - 1) * 6, rows * T + (rows - 1) * 6), 'white')
for i, t in enumerate(tiles): o.paste(t, ((i % cols) * (T + 6), (i // cols) * (T + 6)))
o.save(out, quality=92)
