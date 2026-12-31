"""Contact sheet of images with their file names.  usage: python3 -I contact.py <out.jpg> <cell px> <cols> <img> [<img> ...]"""
import sys, os
from PIL import Image, ImageDraw
out, cell, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cell, rows * (cell + 18)), 'white'); dr = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB'); im.thumbnail((cell, cell))
    x, y = (i % cols) * cell, (i // cols) * (cell + 18)
    sheet.paste(im, (x, y + 18)); dr.text((x + 3, y + 3), os.path.basename(f)[:40] + f' {Image.open(f).size}', fill='black')
sheet.save(out, quality=85); print('wrote', out, sheet.size)
