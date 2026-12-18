"""Contact sheet of images with index numbers. usage: python3 -I tools/contact.py out.jpg cols thumb_w files..."""
import sys
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
th = int(tw * 0.75); rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * (th + 14)), 'white'); dr = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    try: im = Image.open(f).convert('RGB')
    except Exception: continue
    im.thumbnail((tw - 4, th - 4)); x, y = (i % cols) * tw, (i // cols) * (th + 14)
    S.paste(im, (x + 2, y + 2)); dr.text((x + 3, y + th), f'{i} ' + f.split('/')[-1][:28], fill=(200, 0, 0))
S.save(out, quality=85); [print(i, f) for i, f in enumerate(fs)]
