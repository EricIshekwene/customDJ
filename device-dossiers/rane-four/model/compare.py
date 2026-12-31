import sys, json
from PIL import Image, ImageDraw, ImageFont
# usage: compare.py out.jpg width layout(v|h) "Label A" imgA "Label B" imgB [cropA x0,y0,x1,y1 as json or '-']
out, width, layout = sys.argv[1], int(sys.argv[2]), sys.argv[3]
items = [(sys.argv[4], sys.argv[5]), (sys.argv[6], sys.argv[7])]
crops = [('trim' if a == 'trim' else json.loads(a)) if a != '-' else None for a in sys.argv[8:10]] + [None, None]
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', max(16, width // 60))
except Exception: font = ImageFont.load_default()
tiles = []
cell = width if layout == 'v' else width // 2
for (label, path), crop in zip(items, crops):
    im = Image.open(path).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); im = Image.alpha_composite(bg, im).convert('RGB')
    if crop == 'trim':
        from PIL import ImageChops
        bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).point(lambda v: 255 if v > 14 else 0).getbbox(); m = round(im.width * 0.012)
        im = im.crop((max(0, bb[0] - m), max(0, bb[1] - m), min(im.width, bb[2] + m), min(im.height, bb[3] + m)))
    elif crop: im = im.crop(tuple(crop))
    im = im.resize((cell, round(im.height * cell / im.width)), Image.LANCZOS)
    bar = Image.new('RGB', (cell, font.size + 18), (20, 20, 22)); ImageDraw.Draw(bar).text((12, 8), label, fill='white', font=font)
    t = Image.new('RGB', (cell, bar.height + im.height), 'white'); t.paste(bar, (0, 0)); t.paste(im, (0, bar.height)); tiles.append(t)
if layout == 'v':
    o = Image.new('RGB', (cell, sum(t.height for t in tiles) + 8), 'white'); y = 0
    for t in tiles: o.paste(t, (0, y)); y += t.height + 8
else:
    o = Image.new('RGB', (cell * 2 + 8, max(t.height for t in tiles)), 'white'); x = 0
    for t in tiles: o.paste(t, (x, 0)); x += cell + 8
o.save(out, quality=90); print(out, o.size)
