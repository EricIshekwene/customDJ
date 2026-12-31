"""Query a front or rear elevation of the DDJ-REV5 manual in mm (x from the body's left end as drawn, z up from the desk).
usage: python3 -I qface.py <pNN.json> <pdf> <page> <body x0 pt> <body x1 pt> <desk y pt> u0 z0 u1 z1 [min_mm] [--png out --zoom px_per_mm]
The scale is the published width 736 mm over the drawn body width."""
import sys, json, math
a = sys.argv[1:]; js, pdf, page = a[0], a[1], int(a[2]); bx0, bx1, desk = map(float, a[3:6]); u0, z0, u1, z1 = map(float, a[6:10])
mn = float(a[10]) if len(a) > 10 and not a[10].startswith('--') else 0.5
S = 736.0 / (bx1 - bx0)
U = lambda x: (x - bx0) * S; Zf = lambda y: (desk - y) * S
d = json.load(open(js)); seen = set()
for p in sorted(d['paths'], key=lambda p: (-p['y0'], p['x0'])):
    pu0, pu1, pz0, pz1 = U(p['x0']), U(p['x1']), Zf(p['y1']), Zf(p['y0'])
    if pu0 >= u0 and pu1 <= u1 and pz0 >= z0 and pz1 <= z1 and (pu1 - pu0 >= mn or pz1 - pz0 >= mn):
        k = (round(pu0, 1), round(pz0, 1), round(pu1, 1), round(pz1, 1))
        if k in seen: continue
        seen.add(k); f = p['fill']; fs = 'none' if f is None else '%.2f' % (sum(f) / 3)
        print('u %7.2f..%7.2f (c %7.2f w %6.2f)  z %6.2f..%6.2f (c %6.2f h %5.2f)  %-12s F%s' % (pu0, pu1, (pu0 + pu1) / 2, pu1 - pu0, pz0, pz1, (pz0 + pz1) / 2, pz1 - pz0, p['types'][:12], fs))
if '--png' in a:
    import pymupdf as fitz
    from PIL import Image, ImageDraw
    out = a[a.index('--png') + 1]; zpm = float(a[a.index('--zoom') + 1]) if '--zoom' in a else 12.0
    pg = fitz.open(pdf)[page - 1]; clip = fitz.Rect(bx0 + u0 / S, desk - z1 / S, bx0 + u1 / S, desk - z0 / S); zoom = zpm * S
    pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip).save(out)
    im = Image.open(out).convert('RGB'); dr = ImageDraw.Draw(im); k = im.width / (u1 - u0)
    for v in range(int(math.ceil(u0 / 5)) * 5, int(u1) + 1, 5): x = (v - u0) * k; dr.line([(x, 0), (x, im.height)], fill=(0, 160, 255) if v % 10 else (0, 90, 255), width=1); dr.text((x + 2, 2), str(v), fill=(0, 0, 255))
    for v in range(int(math.ceil(z0 / 5)) * 5, int(z1) + 1, 5): y = (z1 - v) * k; dr.line([(0, y), (im.width, y)], fill=(0, 160, 255) if v % 10 else (0, 90, 255), width=1); dr.text((2, y + 2), str(v), fill=(0, 0, 255))
    im.save(out); print('png', out, im.size)
