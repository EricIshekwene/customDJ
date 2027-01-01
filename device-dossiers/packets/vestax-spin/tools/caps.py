from hv import *
import hv


def rect(n, x0, x1, y0, y1, h, s):
    r = R[n]
    X, Y = np.meshgrid(np.arange(x0, x1, 1 / s), np.arange(y0, y1, 1 / s))
    U = (
        project(r["v"], np.c_[X.ravel(), -Y.ravel(), np.full(X.size, h)], r["wh"], V[n][4])
        .reshape(X.shape + (2,))
        .astype(np.float32)
    )
    a = cv2.remap(r["im"], U[..., 0], U[..., 1], cv2.INTER_LINEAR)
    for x in range(int(np.ceil(x0 / 10) * 10), int(x1), 10):
        cv2.line(a, (int((x - x0) * s), 0), (int((x - x0) * s), 6), (0, 0, 255), 1)
        cv2.putText(a, str(x), (int((x - x0) * s) + 2, 10), 0, 0.35, (0, 0, 255), 1)
    for y in range(int(np.ceil(y0 / 10) * 10), int(y1), 10):
        cv2.line(a, (0, int((y - y0) * s)), (a.shape[1], int((y - y0) * s)), (0, 0, 255), 1)
        cv2.putText(a, str(y), (2, int((y - y0) * s) - 2), 0, 0.35, (0, 0, 255), 1)
    cv2.putText(a, f"{n} h{h}", (30, 24), 0, 0.5, (0, 200, 0), 1)
    return a


if __name__ == "__main__":
    for n in ("total", "brear", "owner"):
        a = rect(n, 85, 270, 38, 82, 11.7, 6)
        b = np.hstack(
            [rect(n, 140, 215, 120, 238, 13.7, 5), rect(n, 15, 48, 5, 75, 12.2, 7.5), rect(n, 305, 338, 5, 75, 12.2, 7.5)][:1]
            + [cv2.copyMakeBorder(rect(n, x, x + 33, 5, 75, 12.2, 8), 0, 30, 0, 0, cv2.BORDER_CONSTANT) for x in (15, 305)]
        )
        w = max(a.shape[1], b.shape[1])
        p = lambda q: cv2.copyMakeBorder(q, 0, 0, 0, w - q.shape[1], cv2.BORDER_CONSTANT)
        cv2.imwrite(RAW + f"work/caps-{n}.png", np.vstack([p(a), p(b)]))
