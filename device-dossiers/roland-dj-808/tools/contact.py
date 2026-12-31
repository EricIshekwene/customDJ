"""Contact sheet: python3 -I contact.py out.jpg cols tile_w file1 file2 ... (labels each tile with its index)."""
import sys
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
files = sys.argv[4:]
tiles = []
for f in files:
    im = Image.open(f).convert('RGB')
    th = int(tw * im.size[1] / im.size[0])
    tiles.append(im.resize((tw, th)))
th = max(t.size[1] for t in tiles)
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tw, rows * th), 'white')
d = ImageDraw.Draw(sheet)
for i, t in enumerate(tiles):
    x, y = (i % cols) * tw, (i // cols) * th
    sheet.paste(t, (x, y))
    d.rectangle([x, y, x + 28, y + 16], fill='yellow'); d.text((x + 3, y + 2), str(i), fill='black')
sheet.save(out, quality=85)
for i, f in enumerate(files): print(i, f)
