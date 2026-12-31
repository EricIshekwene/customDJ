"""Contact sheet of images for viewing. usage: python3 -I sheet.py out.jpg cols cellw img1 img2 ..."""
import sys
from PIL import Image, ImageDraw
out, cols, cw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
tiles = []
for f in files:
    im = Image.open(f).convert('RGB'); im.thumbnail((cw, cw * 2)); t = Image.new('RGB', (cw, im.height + 18), 'white'); t.paste(im, (0, 18))
    ImageDraw.Draw(t).text((3, 3), f.split('/')[-1][:60], fill='black'); tiles.append(t)
rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
H = sum(max(t.height for t in r) for r in rows); S = Image.new('RGB', (cw * cols, H), (200, 200, 200)); y = 0
for r in rows:
    for j, t in enumerate(r): S.paste(t, (j * cw, y))
    y += max(t.height for t in r)
S.save(out, quality=85); print(S.size)
