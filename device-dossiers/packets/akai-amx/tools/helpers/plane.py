"""register the printing of the vector drawing with a picture: homography top face (mm) -> picture px, refined by ECC. plane.py name"""

import json, sys, cv2, numpy as np

R = "/home/user/raw/akai-amx/"
PP = 6
OX, OY = 8, 14


def art():
    d = json.load(open(R + "work/top.json"))
    im = np.zeros(((252 + 2 * OY) * PP, (133 + 2 * OX) * PP), np.uint8)
    for q in d["features"]:
        n = int(q["id"][1:])
        if n >= 8600 or not q.get("fill") or q["fill"] in ("none",):
            continue
        if q["y0"] < 2 or q["y1"] > 250:
            continue
        if q.get("pts") is None:
            if q["kind"] in ("rect", "rrect"):
                p = [[q["x0"], q["y0"]], [q["x1"], q["y0"]], [q["x1"], q["y1"]], [q["x0"], q["y1"]]]
            elif q["kind"] in ("circle", "ellipse"):
                t = np.linspace(0, 2 * np.pi, 40)
                p = np.c_[q["x"] + q["w"] / 2 * np.cos(t), q["y"] + q["h"] / 2 * np.sin(t)].tolist()
            else:
                continue
        else:
            p = q["pts"]
        m = np.zeros_like(im)
        cv2.fillPoly(m, [np.round((np.array(p) + [OX, OY]) * PP * 16).astype(int)], 255, cv2.LINE_AA, 4)
        im = cv2.absdiff(im, m)  # holes inside letters
    return im


if __name__ == "__main__":
    a = art()
    cv2.imwrite(R + "work/art.png", a)
    print(a.shape, (a > 128).sum())
