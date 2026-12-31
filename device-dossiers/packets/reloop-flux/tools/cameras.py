"""Cameras of the ten 3,000 px shop photos of the real unit, solved on the printed marks of the unit.
   /home/user/envs/measure/bin/python tools/cameras.py [raw folder]
In:  work/marks.json      corners of printed letters, frames and light windows: place on the manual's drawing (mm) and in the photo (px)
     work/cam-start.json  start values from one joint solve of all ten photos
Out: work/cam-<photo>.json in the format of the kit's camera.py; every fourth mark is kept out of the solve and used as the test.
"""

import json, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

RAW = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("RAW", "/home/user/raw/reloop-flux")
LENS_Z, TOP_Z, FRONT_Y, REAR_Y = 33.09, 34.0, 110.75, 9.32  # where the printed faces lie, mm (see packet.py)
STRAIGHT = ("18689062", "18689068")  # square onto one wall: focal length kept from the joint solve
marks = json.load(open(f"{RAW}/work/marks.json"))
start = json.load(open(f"{RAW}/work/cam-start.json"))["cams"]


def world(face, mm):
    """a mark of the drawing as x right, y toward the rear, z up, from the middle of the unit"""
    x, y = mm[:, 0], mm[:, 1]
    if face == "top":
        lens = (y > 42) & (y < 78) & (x > 4.4) & (x < 155.6)
        return np.c_[x - 80, 60 - y, np.where(lens, LENS_Z, TOP_Z)]
    if face == "front":
        return np.c_[x - 80, np.full(len(mm), 60 - FRONT_Y), 34 - y]
    return np.c_[80 - x, np.full(len(mm), 60 - REAR_Y), 34 - y]


def see(q, X):
    Y = Rotation.from_rotvec(q[3:6]).apply(X) + q[6:9] * 1000
    return 1000 * (q[0] * Y[:, :2] / Y[:, 2:] + q[1:3])


for name, s in start.items():
    X, U = [], []
    for key, m in marks.items():
        if key.startswith(name):
            X.append(world(m["face"], np.array(m["mm"], float)))
            U.append(np.array(m["px"], float))
    X, U = np.vstack(X), np.vstack(U)
    q0 = np.r_[s[0], s[1], s[2], s[4:10]]
    test = np.arange(len(X)) % 4 == 2
    free = np.arange(3, 9) if name in STRAIGHT else np.arange(9)

    def full(v):
        q = q0.copy()
        q[free] = v
        return q

    good = np.ones(len(X), bool)
    for _ in range(3):
        use = good & ~test
        fit = least_squares(
            lambda v: (see(full(v), X[use]) - U[use]).ravel(), q0[free], loss="soft_l1", f_scale=1.0, x_scale="jac"
        )
        q = full(fit.x)
        miss = np.linalg.norm(see(q, X) - U, axis=1)
        good = miss < max(3.0, 4 * np.median(miss))
    R = Rotation.from_rotvec(q[3:6])
    pos = -R.inv().apply(q[6:9] * 1000)
    far = np.linalg.norm(X.mean(0) - pos)
    im = marks[next(k for k in marks if k.startswith(name))]["file"]
    px = next(r["px"] for r in json.load(open(f"{RAW}/sources.json")) if r["file"].endswith(im))
    mm = far / (1000 * q[0])
    out = dict(
        picture=im,
        how="printed letters, frames and light windows of the unit, matched with the manual's drawing",
        frame=px,
        focal_px=round(1000 * q[0], 1),
        centre_px=[round(1000 * q[1], 1), round(1000 * q[2], 1)],
        camera_position_mm=[round(float(v), 1) for v in pos],
        rotation=[[round(float(v), 6) for v in r] for r in R.as_matrix()],
        mm_per_px=round(mm, 4),
        marks=int((good & ~test).sum()),
        of=len(X),
        solve_px=round(float(miss[good & ~test].mean()), 2),
        test_marks=int(test.sum()),
        test_px=round(float(np.median(miss[test])), 2),
    )
    out["test_mm"] = round(out["test_px"] * mm, 3)
    json.dump(out, open(f"{RAW}/work/cam-{name}.json", "w"), indent=1)
    print(
        f"{im}: {out['marks']} marks, solve {out['solve_px']} px; {out['test_marks']} left out: {out['test_px']} px = {out['test_mm']} mm; camera at {out['camera_position_mm']}"
    )
