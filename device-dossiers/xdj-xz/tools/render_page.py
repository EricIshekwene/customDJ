"""(copied from xdj-rx3/tools) Render part of a manual page to PNG for overlays. usage: python3 -I render_page.py <pdf> <page 1-based> <x0,y0,x1,y1 pt> <dpi> <out.png>
Prints the px-per-pt factor and the clip origin so a layout origin in pt can be turned into image px."""
import sys, pymupdf
pdf, pg, clip, dpi, out = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')], float(sys.argv[4]), sys.argv[5]
d = pymupdf.open(pdf); p = d[pg - 1]; z = dpi / 72
pix = p.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=pymupdf.Rect(*clip), alpha=False); pix.save(out)
print({'px_per_pt': z, 'clip_origin_pt': clip[:2], 'size': [pix.width, pix.height]})
