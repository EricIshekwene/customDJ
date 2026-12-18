"""List the vector paths of one PDF page inside a region (pt), with full point lists, and render a gridded crop.
usage: python3 -I tools/vec_region.py <pdf> <page> <x0,y0,x1,y1> [--png out.png --dpi 600 --grid 5] [--min 0] [--pts]
Prints one line per path fully inside the region: bbox, size, item types, fill/stroke grey, and (with --pts) every point."""
import sys, json
import pymupdf as fitz
from PIL import Image, ImageDraw
a = sys.argv[1:]; pdf, page = a[0], int(a[1]); x0, y0, x1, y1 = map(float, a[2].split(','))
doc = fitz.open(pdf); pg = doc[page - 1]
mn = float(a[a.index('--min') + 1]) if '--min' in a else 0.0
for dr in pg.get_drawings():
    r = dr['rect']
    if r.x0 >= x0 - 0.01 and r.x1 <= x1 + 0.01 and r.y0 >= y0 - 0.01 and r.y1 <= y1 + 0.01 and max(r.width, r.height) >= mn:
        g = lambda c: None if c is None else round(sum(c) / len(c), 3)
        line = f'{r.x0:8.2f} {r.y0:8.2f} {r.x1:8.2f} {r.y1:8.2f}  w{r.width:7.2f} h{r.height:7.2f}  {"".join(it[0] for it in dr["items"])[:24]:24s} fill {g(dr.get("fill"))} stroke {g(dr.get("color"))}'
        print(line)
        if '--pts' in a:
            pts = [(round(q.x, 2), round(q.y, 2)) for it in dr['items'] for q in it[1:] if hasattr(q, 'x')]
            print('    ', pts)
if '--png' in a:
    out = a[a.index('--png') + 1]; dpi = int(a[a.index('--dpi') + 1]) if '--dpi' in a else 600; k = dpi / 72
    pix = pg.get_pixmap(dpi=dpi, clip=fitz.Rect(x0, y0, x1, y1)); pix.save(out)
    if '--grid' in a:
        step = float(a[a.index('--grid') + 1]); im = Image.open(out).convert('RGB'); d = ImageDraw.Draw(im)
        x = (int(x0 / step) + 1) * step
        while x < x1: d.line([((x - x0) * k, 0), ((x - x0) * k, im.height)], fill=(255, 0, 0) if x % (step * 5) == 0 else (255, 180, 180), width=1); x += step
        y = (int(y0 / step) + 1) * step
        while y < y1: d.line([(0, (y - y0) * k), (im.width, (y - y0) * k)], fill=(0, 0, 255) if y % (step * 5) == 0 else (180, 180, 255), width=1); y += step
        im.save(out)
    print('png', out)
