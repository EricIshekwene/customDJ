"""Contact sheet of images: python3 -I contact.py out.jpg cols thumbw img1 img2 ..."""
import sys
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
ths = []
for f in files:
    im = Image.open(f).convert('RGB'); im.thumbnail((tw, tw)); ths.append((f.split('/')[-1][:40], im))
rows = (len(ths) + cols - 1) // cols; cell = tw + 20
sheet = Image.new('RGB', (cols * tw, rows * cell), 'white'); d = ImageDraw.Draw(sheet)
for i, (n, im) in enumerate(ths):
    x, y = (i % cols) * tw, (i // cols) * cell; sheet.paste(im, (x, y + 18)); d.text((x + 2, y + 2), f'{i}:{n}', fill='black')
sheet.save(out, quality=85)
