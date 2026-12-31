"""endon.py: the straight picture of the right end (sonovente_69853_5): outline of the unit against the white ground, to a fraction of a pixel"""

import numpy as np
from PIL import Image

im = np.asarray(Image.open("/home/user/raw/akai-fire/photo/sonovente_69853_5.jpg").convert("RGB")).astype(float)
dark = 255 - im.min(2)  # 0 = white ground


def first(v, t=40):  # first crossing of the threshold, interpolated
    k = np.argmax(v > t)
    return np.nan if v[k] <= t else (k if k == 0 else k - (v[k] - t) / max(v[k] - v[k - 1], 1e-6))


H, W = dark.shape
top = np.array([first(dark[:, x]) for x in range(W)])
bot = np.array([H - 1 - first(dark[::-1, x]) for x in range(W)])
left = np.array([first(dark[y]) for y in range(H)])
right = np.array([W - 1 - first(dark[y, ::-1]) for y in range(H)])
if __name__ == "__main__":
    ys = [y for y in range(H) if left[y] == left[y]]
    print("rows", ys[0], ys[-1])
    for y in list(range(ys[0], ys[-1] + 1, 4)):
        print("y", y, "left %.2f right %.2f" % (left[y], right[y]))
