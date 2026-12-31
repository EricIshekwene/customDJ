"""Contact sheet of images: python3 -I contact.py out.jpg cols thumb img1 img2 ..."""
import sys
from PIL import Image, ImageDraw
out, cols, th = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]
rows = (len(fs) + cols - 1) // cols
sheet = Image.new('RGB', (cols * th, rows * (th + 14)), 'white'); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.thumbnail((th, th))
    x, y = (i % cols) * th, (i // cols) * (th + 14)
    sheet.paste(im, (x, y + 14)); d.text((x + 2, y + 1), f.split('/')[-1][:40], fill='black')
sheet.save(out, quality=85)
