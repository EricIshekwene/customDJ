"""Contact sheet of images (private preview). usage: python3 -I contact.py <out.jpg> <cols> <thumb_px> <img> [...]"""
import sys, os
from PIL import Image, ImageDraw
out, cols, tp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
rows = (len(fs) + cols - 1) // cols; sheet = Image.new('RGB', (cols * tp, rows * (tp + 16)), (40, 40, 40)); dr = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    try:
        im = Image.open(f); im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (90, 90, 90, 255)); im = Image.alpha_composite(bg, im).convert('RGB')
        sz = im.size; im.thumbnail((tp, tp))
    except Exception as e: print('skip', f, e); continue
    x, y = (i % cols) * tp, (i // cols) * (tp + 16); sheet.paste(im, (x, y + 16)); dr.text((x + 2, y + 2), f'{i} {os.path.basename(f)[:34]} {sz[0]}x{sz[1]}', fill=(255, 255, 0))
sheet.save(out, quality=82); print('wrote', out, len(fs))
