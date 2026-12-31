"""Contact sheet of images (for looking). usage: python3 -I tools/sheet.py out.jpg cols thumb_w img1 img2 ..."""
import sys, os
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
ims = []
for f in fs:
    try:
        im = Image.open(f)
        if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg
        im = im.convert('RGB'); im.thumbnail((tw, tw)); ims.append((os.path.basename(f), im))
    except Exception as e: print('skip', f, e)
th = max(i.height for _, i in ims) + 16; rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * th), 'white'); dr = ImageDraw.Draw(S)
for k, (n, im) in enumerate(ims):
    x, y = (k % cols) * tw, (k // cols) * th; S.paste(im, (x, y + 14)); dr.text((x + 2, y), n[:40], fill=(200, 0, 0))
S.save(out, quality=85); print(out, S.size)
