"""Find and read to-scale vector drawings in manuals.

usage:
  python3 -I pdf_vectors.py scan <pdf> [<pdf> ...]          # per page: number of vector paths, images, text size; best pages first
  python3 -I pdf_vectors.py dump <pdf> <page 1-based> <out.json> [--png out.png --dpi 200]
       # every path on the page: bbox (pt), item types (l=line, c=curve, re=rect, qu=quad), fill and stroke colour, width,
       # plus every text span with its bbox. Scale to mm afterwards with one published size (tag `drw`).
A page whose top-panel drawing is vector usually has several hundred to thousands of paths and few or no images.
"""
import sys, json
import pymupdf as fitz

def scan(paths):
    rows = []
    for p in paths:
        try: doc = fitz.open(p)
        except Exception as e: print('cannot open', p, e); continue
        for i, pg in enumerate(doc):
            try: n = len(pg.get_drawings())
            except Exception: n = -1
            imgs = len(pg.get_images()); txt = len(pg.get_text('text'))
            rows.append((n, p, i + 1, imgs, txt, [round(v) for v in pg.rect]))
    rows.sort(key=lambda r: -r[0])
    for n, p, i, imgs, txt, rect in rows[:40]: print(f'{n:6d} paths  {imgs:3d} images  {txt:6d} chars  page {i:3d}  {rect}  {p}')

def dump(p, page, out, png=None, dpi=200):
    doc = fitz.open(p); pg = doc[page - 1]; items = []
    for dr in pg.get_drawings():
        r = dr['rect']; types = ''.join(it[0] for it in dr['items'])
        items.append({'x0': round(r.x0, 3), 'y0': round(r.y0, 3), 'x1': round(r.x1, 3), 'y1': round(r.y1, 3), 'w': round(r.width, 3), 'h': round(r.height, 3),
                      'types': types, 'fill': dr.get('fill'), 'color': dr.get('color'), 'width': dr.get('width'), 'closed': dr.get('closePath'),
                      'pts': [[round(q.x, 3), round(q.y, 3)] for it in dr['items'] for q in it[1:] if hasattr(q, 'x')][:64]})
    spans = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip(): spans.append({'text': s['text'], 'bbox': [round(v, 2) for v in s['bbox']], 'size': round(s['size'], 2), 'color': s['color']})
    json.dump({'pdf': p, 'page': page, 'page_rect_pt': list(pg.rect), 'paths': items, 'text': spans}, open(out, 'w'))
    print(len(items), 'paths', len(spans), 'text spans ->', out)
    if png: pg.get_pixmap(dpi=dpi).save(png); print('page image ->', png, f'({dpi} dpi, {dpi / 72:.4f} px per pt)')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'scan': scan(a[1:])
    elif a[0] == 'dump':
        png = a[a.index('--png') + 1] if '--png' in a else None; dpi = int(a[a.index('--dpi') + 1]) if '--dpi' in a else 200
        dump(a[1], int(a[2]), a[3], png, dpi)
