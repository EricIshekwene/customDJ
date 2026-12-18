"""Shared helpers to read the DJM-A9 manual's vector pages (PyMuPDF), with full path points.
usage (as a module from tools/): from vec import load; paths, spans = load(pdf, page)
Each path: dict(bbox=(x0,y0,x1,y1), types, fill, color, width, pts=[(x,y)...], items=raw items).
Red callout boxes (stroke ~(0.93,0.11,0.14)) and their white halos (stroke white, width 3) are flagged 'annot'."""
import pymupdf as fitz

def load(pdf, page):
    doc = fitz.open(pdf); pg = doc[page - 1]; out = []
    for dr in pg.get_drawings():
        r = dr['rect']; pts = []
        for it in dr['items']:
            for q in it[1:]:
                if hasattr(q, 'x'): pts.append((q.x, q.y))
                elif hasattr(q, 'x0'): pts += [(q.x0, q.y0), (q.x1, q.y0), (q.x1, q.y1), (q.x0, q.y1)]
                elif hasattr(q, 'ul'): pts += [(q.ul.x, q.ul.y), (q.ur.x, q.ur.y), (q.lr.x, q.lr.y), (q.ll.x, q.ll.y)]
        col = dr.get('color'); w = dr.get('width')
        annot = bool(col and ((col[0] > 0.9 and col[1] < 0.2) or (min(col) > 0.99 and (w or 0) >= 2.9)))
        out.append({'bbox': (r.x0, r.y0, r.x1, r.y1), 'types': ''.join(it[0] for it in dr['items']), 'fill': dr.get('fill'),
                    'color': col, 'width': w, 'pts': pts, 'items': dr['items'], 'annot': annot})
    spans = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if s['text'].strip(): spans.append({'text': s['text'], 'bbox': s['bbox'], 'size': s['size']})
    return out, spans
