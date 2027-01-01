import json, sys, subprocess

sys.path.insert(0, ".")
from keybox import rr

W, D = 239, 200.84
b = lambda i, z, r: [[float(q) for q in p] for p in rr(W / 2, D / 2, W - 2 * i, D - 2 * i, r, z)]
L = [
    ["g", b(2.48, 0, 4.55)],
    ["g", b(0.47, -2.2, 6.55)],
    ["y", b(0, -13.2, 7.03)],
    ["y", b(0.3, -13.4, 7)],
    ["y", b(0.5, -16.9, 6.5)],
    ["c", b(7.2, -19.6, 3)],
    ["m", b(7.2, -20.2, 3)],
]
s = json.dumps(L)
for box, o in (("40,570,140,690", "u1"), ("1050,570,1150,690", "u2")):
    subprocess.run([sys.executable, "rv.py", "R1", box, "10", f"../work/{o}.png", s])
subprocess.run([sys.executable, "rv.py", "H2", "160,440,320,530", "9", "../work/u3.png", s])
subprocess.run([sys.executable, "rv.py", "M1", "0,240,110,350", "10", "../work/u4.png", s])
subprocess.run([sys.executable, "rv.py", "M1", "930,190,1010,300", "10", "../work/u5.png", s])
import cv2, numpy as np

A = [cv2.imread(f"../work/u{i}.png") for i in (1, 2, 4, 5)]
h = max(a.shape[0] for a in A)
cv2.imwrite("../work/u.png", np.hstack([cv2.copyMakeBorder(a, 0, h - a.shape[0], 0, 6, cv2.BORDER_CONSTANT) for a in A]))
