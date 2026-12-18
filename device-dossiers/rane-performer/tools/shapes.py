"""Find closed outlines (keys, pads, frames, round knobs) on a clean redraw of a manual vector page.
usage: python3 -I shapes.py <clean.png> <dpi> <clip_x0_pt> <clip_y0_pt> <origin_x_pt> <origin_y_pt> <mm_per_pt> [min_mm max_mm]
Prints every enclosed region (the inside of a drawn outline) as centre x,y and size w,d in mm from the origin
(the module's rear-left corner on the drawing), with its fill ratio (1.0 = rectangle, 0.785 = circle)."""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0], cv2.IMREAD_GRAYSCALE); dpi = float(a[1]); cx0, cy0, ox, oy, s = map(float, a[2:7])
lo, hi = (float(a[7]), float(a[8])) if len(a) > 8 else (2.0, 60.0)
k = dpi / 72.0  # px per pt
ink = (im < 160).astype(np.uint8) * 255
n, lab, st, cen = cv2.connectedComponentsWithStats(255 - ink, connectivity=4)
out = []
for i in range(1, n):
    x, y, w, h, area = st[i]
    if x == 0 or y == 0 or x + w >= im.shape[1] or y + h >= im.shape[0]: continue
    wm, hm = w / k * s, h / k * s
    if not (lo <= wm <= hi and lo <= hm <= hi): continue
    fill = area / float(w * h)
    mx = ((x + w / 2) / k + cx0 - ox) * s; my = ((y + h / 2) / k + cy0 - oy) * s
    # outer edge of the drawn outline: walk out from the region along its centre lines until a white run of gap_mm
    gap = max(3, int(round(0.55 / s * k))); cyp, cxp = int(y + h / 2), int(x + w / 2)
    def walk(x_, y_, dx, dy):
        run = 0; last_ink = None
        while 0 <= x_ < im.shape[1] and 0 <= y_ < im.shape[0]:
            if ink[y_, x_]: run = 0; last_ink = (x_, y_)
            elif last_ink is not None:
                run += 1
                if run >= gap: break
            x_ += dx; y_ += dy
        return last_ink
    r_ = walk(x + w, cyp, 1, 0); l_ = walk(x - 1, cyp, -1, 0); b_ = walk(cxp, y + h, 0, 1); t_ = walk(cxp, y - 1, 0, -1)
    ow = oh = None; omx, omy = mx, my
    if r_ and l_ and b_ and t_:
        ow = (r_[0] - l_[0] + 1) / k * s; oh = (b_[1] - t_[1] + 1) / k * s
        omx = (((r_[0] + l_[0] + 1) / 2) / k + cx0 - ox) * s; omy = (((b_[1] + t_[1] + 1) / 2) / k + cy0 - oy) * s
    out.append((round(my, 2), round(mx, 2), round(wm, 2), round(hm, 2), round(fill, 3), round(omx, 2), round(omy, 2), round(ow or 0, 2), round(oh or 0, 2)))
for r in sorted(out): print('y %7.2f  x %7.2f  w %6.2f  d %6.2f  fill %.3f | outer x %7.2f y %7.2f w %6.2f d %6.2f' % r)
print(len(out), 'regions')
