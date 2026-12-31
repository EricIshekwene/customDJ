"""Dump every path of a manual page with ALL its points (pdf_vectors.py keeps only 64 per path).
usage: python3 -I tools/vec_full.py <pdf> <page 1-based> <out.json>
Each path: bbox, fill, stroke colour, width, and 'segs': list of polylines (curves flattened to their control points)."""
import sys, json
import pymupdf as fitz
pdf, page, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
pg = fitz.open(pdf)[page - 1]; res = []
for dr in pg.get_drawings():
    segs = []; cur = []
    for it in dr['items']:
        if it[0] == 'l': a, b = it[1], it[2]
        elif it[0] == 'c': a, b = it[1], it[4]
        elif it[0] == 're':
            r = it[1]; segs.append([[r.x0, r.y0], [r.x1, r.y0], [r.x1, r.y1], [r.x0, r.y1], [r.x0, r.y0]]); cur = []; continue
        elif it[0] == 'qu':
            q = it[1]; segs.append([[q.ul.x, q.ul.y], [q.ur.x, q.ur.y], [q.lr.x, q.lr.y], [q.ll.x, q.ll.y], [q.ul.x, q.ul.y]]); cur = []; continue
        else: continue
        if cur and abs(cur[-1][0] - a.x) < 1e-3 and abs(cur[-1][1] - a.y) < 1e-3: cur.append([b.x, b.y])
        else:
            if len(cur) > 1: segs.append(cur)
            cur = [[a.x, a.y], [b.x, b.y]]
    if len(cur) > 1: segs.append(cur)
    r = dr['rect']
    res.append({'bbox': [r.x0, r.y0, r.x1, r.y1], 'fill': dr.get('fill'), 'color': dr.get('color'), 'width': dr.get('width'),
                'segs': [[[round(x, 3), round(y, 3)] for x, y in s] for s in segs]})
json.dump({'pdf': pdf, 'page': page, 'paths': res}, open(out, 'w'))
print(len(res), 'paths', sum(len(p['segs']) for p in res), 'polylines ->', out)
