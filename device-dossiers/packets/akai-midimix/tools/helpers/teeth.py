import sys

sys.path.insert(0, "/home/user/raw/akai-midimix/scripts")
from look import *

prof = [[7.53, 0], [7.07, 0.73], [6.44, 1.87], [5.89, 3.25], [5.45, 5.0], [5.2, 6.7], [5.0, 7.3], [4.8, 7.6]]
zz = np.linspace(7.6, 2.5, 60)
rr = np.interp(zz, [p[1] for p in prof], [p[0] for p in prof])
rows = []
for k, x, y in (
    ("A1", 69.29, 92.42),
    ("A1", 44.19, 92.42),
    ("A1", 94.4, 92.42),
    ("H1", 194.81, 92.42),
    ("R1", 194.81, 28.13),
    ("R1", 169.71, 28.13),
):
    im = cv2.imread(C[k]["file"]).astype(np.float32)
    an = np.radians(np.arange(-90, 270, 0.4))
    X = np.array([[x + r * np.sin(a), y - r * np.cos(a), z] for z, r in zip(zz, rr) for a in an])
    q = P(k, X).astype(np.float32).reshape(len(zz), len(an), 2)
    a = cv2.remap(im, q[:, :, 0], q[:, :, 1], 1)
    a = np.clip(a * 2 + 10, 0, 255).astype(np.uint8)
    a = cv2.resize(a, (1800, 170))
    for d in range(-90, 271, 10):
        cv2.line(a, (int((d + 90) * 5), 0), (int((d + 90) * 5), 6 if d % 30 else 14), (0, 200, 255), 1)
    for d in range(-90, 270, 30):
        cv2.putText(a, str(d), ((d + 90) * 5 + 3, 24), 0, 0.4, (0, 200, 255), 1)
    cv2.putText(a, k, (5, 160), 0, 0.5, (0, 255, 0), 1)
    rows.append(a)
cv2.imwrite(R + "work/teeth.png", np.vstack(rows))
