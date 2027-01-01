import numpy as np
from PIL import Image
from scipy import ndimage as nd

R = "/home/user/raw/akai-lpd8-mk2/photo/"
G = {}


def img(n):
    if n not in G:
        im = Image.open(R + n)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bg = Image.new("RGBA", im.size, "white")
            bg.alpha_composite(im)
            im = bg
        G[n] = np.asarray(im.convert("RGB")).astype(float)
    return G[n]


def edge(n, axis, at, lo, hi, w=2, ch=None, k=6):
    "edges along axis ('x': across a row band at y=at; 'y': down a column band at x=at); returns [(pos,strength)]"
    a = img(n)
    a = a.mean(2) if ch is None else a[:, :, ch]
    p = a[int(at - w) : int(at + w + 1), :].mean(0) if axis == "x" else a[:, int(at - w) : int(at + w + 1)].mean(1)
    g = nd.gaussian_filter1d(p, 0.7, order=1)
    out = []
    for i in range(int(lo), int(hi)):
        if abs(g[i]) >= abs(g[i - 1]) and abs(g[i]) > abs(g[i + 1]) and abs(g[i]) > k:
            d = (abs(g[i - 1]) - abs(g[i + 1])) / (2 * (abs(g[i - 1]) - 2 * abs(g[i]) + abs(g[i + 1])) + 1e-9)
            out.append((round(i + d + 0.5, 2), round(g[i], 1)))
    return out
