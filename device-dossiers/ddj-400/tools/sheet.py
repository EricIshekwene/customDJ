"""Contact sheet of images (private look-up). usage: sheet.py <out.jpg> <cols> <cell_w> <img> [<img> ...]"""
import sys
from PIL import Image, ImageDraw
out, cols, cw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
cells = []
for f in fs:
    im = Image.open(f)
    if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); im = Image.alpha_composite(bg, im)
    im = im.convert('RGB'); im.thumbnail((cw, cw)); cells.append((f, im))
ch = max(im.height for _, im in cells) + 16; rows = (len(cells) + cols - 1) // cols
S = Image.new('RGB', (cols * cw, rows * ch), 'white'); d = ImageDraw.Draw(S)
for i, (f, im) in enumerate(cells):
    x, y = (i % cols) * cw, (i // cols) * ch; S.paste(im, (x, y + 14)); d.text((x + 2, y + 1), f.split('/')[-1][:40], fill='black')
S.save(out, quality=85); print(out, S.size)
