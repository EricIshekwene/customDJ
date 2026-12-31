"""Full vector dump of one manual page (no point truncation) for djm-s7 measuring (adapted from djm-s11/tools/vec.py).
usage: python3 -I tools/vec.py <pdf> <page 1-based> <out.json>
Each path: bbox (pt), item string (l/c/re/qu), fill, stroke colour, width, and every point."""
import sys, json
import pymupdf as fitz

pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
pg = fitz.open(pdf)[page - 1]
items = []
for i, dr in enumerate(pg.get_drawings()):
    r = dr['rect']
    pts = []
    for it in dr['items']:
        for q in it[1:]:
            if hasattr(q, 'x'): pts.append([round(q.x, 3), round(q.y, 3)])
            elif hasattr(q, 'x0'): pts += [[round(q.x0, 3), round(q.y0, 3)], [round(q.x1, 3), round(q.y1, 3)]]
            elif hasattr(q, 'ul'): pts += [[round(p.x, 3), round(p.y, 3)] for p in (q.ul, q.ur, q.lr, q.ll)]
    items.append({'i': i, 'x0': round(r.x0, 3), 'y0': round(r.y0, 3), 'x1': round(r.x1, 3), 'y1': round(r.y1, 3),
                  'w': round(r.width, 3), 'h': round(r.height, 3), 'types': ''.join(it[0] for it in dr['items']),
                  'fill': dr.get('fill'), 'color': dr.get('color'), 'width': dr.get('width'), 'pts': pts})
spans = []
for b in pg.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for s in l['spans']:
            if s['text'].strip(): spans.append({'text': s['text'], 'bbox': [round(v, 2) for v in s['bbox']], 'size': round(s['size'], 2)})
json.dump({'pdf': pdf, 'page': page, 'paths': items, 'text': spans}, open(out, 'w'))
print(len(items), 'paths ->', out)
