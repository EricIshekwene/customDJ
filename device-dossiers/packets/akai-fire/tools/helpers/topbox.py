"""topbox.py <picture> : outline of the dark body on a straight top picture, found as the steepest light-to-dark step along many rows and columns; prints median, spread and width/depth"""

import sys, numpy as np
from PIL import Image

a = np.asarray(Image.open(sys.argv[1]).convert("L")).astype(float)
Hh, Ww = a.shape


def edge(v, frm, to):
    """sub-pixel place of the strongest step between frm and to (outside to inside)"""
    s = v[frm:to] if frm < to else v[to:frm][::-1]
    g = -(np.convolve(s, [1, 1, 1, 0, -1, -1, -1], "valid")) * -1
    g = np.array([s[max(0, i - 3) : i].mean() - s[i : i + 3].mean() if 3 <= i < len(s) - 3 else 0 for i in range(len(s))])
    k = int(g.argmax())
    w = g[max(0, k - 2) : k + 3]
    k = (np.arange(max(0, k - 2), max(0, k - 2) + len(w)) * w).sum() / w.sum()
    return (frm + k, g.max()) if frm < to else (frm - k, g.max())


rows, cols = range(int(0.25 * Hh), int(0.75 * Hh), 7), range(int(0.2 * Ww), int(0.8 * Ww), 11)
L = np.array([edge(a[y], 2, Ww // 5)[0] for y in rows])
R = np.array([edge(a[y], Ww - 2, Ww - Ww // 5)[0] for y in rows])
T = np.array([edge(a[:, x], 2, Hh // 2 - Hh // 8)[0] for x in cols])
B = np.array([edge(a[:, x], Hh - 2, Hh // 2 + Hh // 8)[0] for x in cols])
for n, v in (("left", L), ("right", R), ("top", T), ("bottom", B)):
    print("%-7s median %.2f   middle half %.2f..%.2f   n %d" % (n, np.median(v), *np.percentile(v, [25, 75]), len(v)))
w, d = np.median(R) - np.median(L), np.median(B) - np.median(T)
print(
    "box %.1f,%.1f,%.1f,%.1f   width %.2f depth %.2f   width/depth %.4f   (316/166 = %.4f, off %.2f %%)"
    % (np.median(L), np.median(T), np.median(R), np.median(B), w, d, w / d, 316 / 166, 100 * (w / d / (316 / 166) - 1))
)
