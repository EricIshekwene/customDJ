"""Contact sheet of images (private, for looking).  usage: python3 -I sheet.py <out.jpg> <img> [<img> ...]"""
import sys, os
from PIL import Image, ImageDraw
out = sys.argv[1]; files = sys.argv[2:]; tw, th = 400, 260; cols = 4; rows = (len(files) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * (th + 18)), (40, 40, 40)); d = ImageDraw.Draw(S)
for i, f in enumerate(files):
    try:
        im = Image.open(f); im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); im = Image.alpha_composite(bg, im).convert('RGB')
        sz = im.size; im.thumbnail((tw, th)); x, y = (i % cols) * tw, (i // cols) * (th + 18); S.paste(im, (x, y + 18))
        d.text((x + 3, y + 3), f'{i} {os.path.basename(f)[:40]} {sz[0]}x{sz[1]}', fill=(255, 255, 0))
    except Exception as e: print(f, e)
S.save(out, quality=85); print(out, S.size)
