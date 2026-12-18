"""Contact sheet of images. usage: python3 -I contact.py out.jpg cols cell_w img1 img2 ..."""
import sys, os
from PIL import Image, ImageDraw
out, cols, cw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
tiles = []
for f in files:
    im = Image.open(f)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg
    im = im.convert('RGB'); s = cw / im.width; im = im.resize((cw, int(im.height * s)))
    t = Image.new('RGB', (cw, im.height + 18), 'white'); t.paste(im, (0, 18)); ImageDraw.Draw(t).text((3, 2), os.path.basename(f)[:60] + f' {Image.open(f).size}', fill='black'); tiles.append(t)
rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
H = sum(max(t.height for t in r) for r in rows); o = Image.new('RGB', (cols * cw + (cols - 1) * 6, H + 6 * len(rows)), (200, 200, 200)); y = 0
for r in rows:
    for i, t in enumerate(r): o.paste(t, (i * (cw + 6), y))
    y += max(t.height for t in r) + 6
o.save(out, quality=85); print(out, o.size)
