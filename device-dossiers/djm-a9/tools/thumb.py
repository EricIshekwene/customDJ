"""Contact sheet of images (private viewing aid).  usage: python3 -I tools/thumb.py <out.jpg> <cell_px> <img> [<img> ...]"""
import sys, math
from PIL import Image, ImageDraw
out, cell = sys.argv[1], int(sys.argv[2]); fs = sys.argv[3:]; n = len(fs); cols = min(n, 4); rows = math.ceil(n / cols)
sheet = Image.new('RGB', (cols * cell, rows * (cell + 16)), 'white'); dr = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(f)
    if im.mode in ('RGBA', 'P', 'LA'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im)
    im = im.convert('RGB'); im.thumbnail((cell, cell)); x, y = (i % cols) * cell, (i // cols) * (cell + 16)
    sheet.paste(im, (x, y + 16)); dr.text((x + 2, y + 2), f.split('/')[-1][:60], fill='black')
sheet.save(out, quality=85)
