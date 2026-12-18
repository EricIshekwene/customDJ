"""Contact sheet of images: python3 -I contact.py out.jpg cols thumb_px img1 img2 ..."""
import sys
from PIL import Image, ImageDraw
out, cols, tp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tp, rows * (tp + 16)), 'white'); d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB'); w, h = im.size; im.thumbnail((tp, tp))
    x, y = (i % cols) * tp, (i // cols) * (tp + 16)
    sheet.paste(im, (x, y)); d.text((x + 2, y + tp + 2), f.split('/')[-1][-34:] + f' {w}x{h}', fill='black')
sheet.save(out, quality=85)
