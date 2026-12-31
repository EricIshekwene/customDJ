"""under.py: feet (black discs) and screw wells (dark red) of the underside photo, in pixels, with their outlines fitted as ellipses"""

import glob, numpy as np, cv2, json

f = glob.glob("/home/user/raw/akai-fire/photo/long-mcquade_lg*161815537*")[0]
from PIL import Image

im = np.asarray(Image.open(f).convert("RGB")).astype(int)
r, g, b = im[..., 0], im[..., 1], im[..., 2]


def blobs(m, a0, a1):
    n, lab, st, c = cv2.connectedComponentsWithStats(m.astype("uint8"), connectivity=8)
    out = []
    for i in range(1, n):
        if a0 <= st[i][4] <= a1:
            cn, _ = cv2.findContours((lab == i).astype("uint8"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            q = max(cn, key=len)
            e = cv2.fitEllipse(q) if len(q) >= 5 else None
            out.append(
                (
                    st[i][:5].tolist(),
                    [round(float(v), 2) for v in c[i]],
                    None if e is None else [round(float(v), 2) for v in (*e[0], *e[1], e[2])],
                )
            )
    return out


red = (r > 150) & (g < 80)
box = (slice(355, 800), slice(45, 1085))
if __name__ == "__main__":
    print("black (feet)")
    m = np.zeros(r.shape, bool)
    m[box] = (r < 120)[box] & (g < 90)[box]
    for q in blobs(m, 200, 3000):
        print(q)
    print("dark red (wells)")
    m = np.zeros(r.shape, bool)
    m[box] = ((r < 205) & (g < 60) & (b < 70))[box]
    for q in blobs(m, 12, 260):
        print(q)
