"""Redraw one manual page's vector paths by fill colour, so the drawing can be read without the callout bubbles.

usage: python3 -I vector_layers.py <pdf> <page 1-based> <x0,y0,x1,y1 clip in pt> <dpi> <out_prefix>
Writes <out_prefix>-grey.png (the line drawing: fill grey ~0.21), <out_prefix>-black.png (printed legends, scales,
pad fills and logos: fill black, without the round callout bubbles) and <out_prefix>-all.png (everything). Each path is redrawn with PyMuPDF's Shape (same curves,
same even-odd rule), so the geometry is exactly the PDF's. The pixel scale is dpi / 72 px per pt.
"""
import sys
import pymupdf as fitz

pdf, page, clip, dpi, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], int(sys.argv[4]), sys.argv[5]
src = fitz.open(pdf)[page - 1]
drs = src.get_drawings()


def kind(dr):
    f = dr.get('fill')
    if not f: return 'stroke'
    v = round(f[0], 2)
    if abs(v - 0.21) < 0.02: return 'grey'
    r = dr['rect']
    if v <= 0.02 and 10.6 < r.width < 11.8 and 10.6 < r.height < 11.8 and all(it[0] == 'c' for it in dr['items']): return 'callout'
    if v <= 0.02: return 'black'
    if v >= 0.98: return 'white'
    return 'other'


def redraw(keep, name, recolour=None):
    doc = fitz.open(); pg = doc.new_page(width=src.rect.width, height=src.rect.height); sh = pg.new_shape()
    for dr in drs:
        k = kind(dr)
        if k not in keep: continue
        for it in dr['items']:
            t = it[0]
            if t == 'l': sh.draw_line(it[1], it[2])
            elif t == 'c': sh.draw_bezier(it[1], it[2], it[3], it[4])
            elif t == 're': sh.draw_rect(it[1])
            elif t == 'qu': sh.draw_quad(it[1])
        fill = dr.get('fill'); col = dr.get('color')
        if recolour and k in recolour: fill = recolour[k]
        sh.finish(fill=fill, color=col if not fill else None, width=dr.get('width') or 0, even_odd=dr.get('even_odd', False), closePath=dr.get('closePath', False))
    sh.commit()
    pix = pg.get_pixmap(dpi=dpi, clip=fitz.Rect(*clip)); pix.save(f'{out}-{name}.png'); print('wrote', f'{out}-{name}.png', pix.width, pix.height)


redraw({'grey', 'other', 'stroke'}, 'grey', {'grey': (0, 0, 0)})
redraw({'black'}, 'black')  # legends, scales, pads, logos (callout bubbles left out)
redraw({'grey', 'black', 'white', 'other', 'stroke'}, 'all')
