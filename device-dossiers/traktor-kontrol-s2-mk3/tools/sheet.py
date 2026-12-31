"""Contact sheet of images: python3 -I sheet.py out.jpg cols thumbw file..."""
import sys
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
files = sys.argv[4:]
th = int(tw * 0.66)
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tw, rows * (th + 14)), 'white')
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB')
    im.thumbnail((tw - 4, th - 4))
    x, y = (i % cols) * tw, (i // cols) * (th + 14)
    sheet.paste(im, (x + 2, y + 2))
    d.text((x + 2, y + th), f.split('/')[-1][:40], fill='black')
sheet.save(out, quality=85)
