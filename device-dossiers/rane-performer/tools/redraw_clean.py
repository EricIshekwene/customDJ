"""Redraw one manual page's vector paths without the numbered callout bubbles, so controls under them can be read.
usage: python3 -I redraw_clean.py <pdf> <page> <out.png> <dpi> x0 y0 x1 y1 [callout_dia_pt]
Callouts = filled circles of the given diameter (default 7.79 pt); every path and text span whose centre lies inside one
is dropped. Text spans are redrawn in black at their own size (font differs). Output covers the clip x0..x1, y0..y1 (pt)."""
import sys, math
import pymupdf
a = sys.argv[1:]; pdf, pno, out, dpi = a[0], int(a[1]), a[2], int(a[3]); clip = pymupdf.Rect(*map(float, a[4:8]))
cd = float(a[8]) if len(a) > 8 else 7.79
src = pymupdf.open(pdf); pg = src[pno - 1]; dr = pg.get_drawings()
calls = []
for p in dr:
    r = p['rect']
    if p.get('fill') is not None and abs(r.width - cd) < 0.25 and abs(r.height - cd) < 0.25: calls.append(((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2, r.width / 2 + 0.3))
def inside(x, y): return any(math.hypot(x - cx, y - cy) <= rr for cx, cy, rr in calls)
doc = pymupdf.open(); np_ = doc.new_page(width=pg.rect.width, height=pg.rect.height); sh = np_.new_shape()
kept = 0
for p in dr:
    r = p['rect']
    if inside((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2): continue
    for it in p['items']:
        k = it[0]
        if k == 'l': sh.draw_line(it[1], it[2])
        elif k == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
        elif k == 're': sh.draw_rect(it[1])
        elif k == 'qu': sh.draw_quad(it[1])
    fill = p.get('fill'); col = p.get('color')
    if fill is not None and sum(fill) > 2.4: fill = None  # drop light background fills so outlines stay readable
    sh.finish(color=col, fill=fill, width=p.get('width') or 0.1, closePath=p.get('closePath', False), even_odd=p.get('even_odd', False))
    kept += 1
for b in pg.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for s in l['spans']:
            x0, y0, x1, y1 = s['bbox']
            if not s['text'].strip() or inside((x0 + x1) / 2, (y0 + y1) / 2): continue
            try: sh.insert_text((s['origin'][0], s['origin'][1]), s['text'], fontsize=s['size'], color=(0.2, 0.2, 0.9))
            except Exception: pass
sh.commit(); np_.get_pixmap(dpi=dpi, clip=clip).save(out)
print('callouts', len(calls), 'paths kept', kept, '->', out)
