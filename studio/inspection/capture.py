"""Recover angular-view labels from a fixed image-to-image registration.

No model or node data is used here. The homography is a coarse search prior.
Control centers are measured on the target image, then mapped back into its
native pixel coordinates. Near-planar keys avoid large parallax on tall knobs.
"""

import cv2
import numpy as np

from optical import top as top_points


def discover(top, im, d, ref, m):
    w, dep = d["top_panel"]["size_mm"]
    fixed = {q["id"]: q for q in d["top_panel"]["controls"]}
    design = {k: [a["x"], a["y"]] for k, a in fixed.items()}

    a, extras = top_points(top, w, dep, fixed, design, ref)
    ox, oy = extras.get("_origin", ref.get("bounds", [None, None])[:2])
    ppm = extras["pixelsPerMm"]
    W = top.shape[1]

    H = np.array(m["homography"])
    rect = cv2.warpPerspective(
        im,
        H,
        (W, top.shape[0]),
        flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
        borderValue=(255, 255, 255),
    )
    # Skip tall knobs. The homography only locates control areas, with no
    # influence on measured positions or the held-out 3D solve.
    shape = {k: v for k, v in fixed.items() if v["type"] in ("button", "performance_pad")}
    pairs, meta = top_points(rect, w, dep, shape, design, dict(bounds=[ox, oy, ox + w * ppm]))
    if len(pairs) < 12:
        raise ValueError(f"only {len(pairs)}")
    labels = list(pairs)
    points = np.array([design[k] for k in labels])
    px = cv2.perspectiveTransform(np.array([v[1] for v in pairs.values()])[:, None], H)[:, 0]
    # Farthest-point anchor selection on control layout only.
    chosen = []
    dist = np.linalg.norm((points - points.mean(0)) / [w, dep], axis=1)
    for i in range(max(6, int(len(labels) * 0.44))):
        idx = int(dist.argmax())
        chosen.append(idx)
        cur = np.linalg.norm((points - points[idx]) / [w, dep], axis=1)
        dist = cur if i == 0 else np.minimum(dist, cur)
    items = [(k, np.round(p, 2).tolist()) for k, p in zip(labels, px)]
    anchors = dict(v for i, v in enumerate(items) if i in chosen)
    test = dict(v for i, v in enumerate(items) if i not in chosen)
    return dict(
        file=m["file"],
        name=m["name"],
        kind=m["kind"],
        frame=[im.shape[1], 0],
        anchors=anchors,
        test=test,
        observations="rectified contours",
        homography=H.tolist(),
        searchSpan=meta["span"],
    )


def radial_center(image, approximate, radius):
    """Intersect radial highlights on the turned top of a raised metal lamp.

    Away from the annular edge, intensity gradients are approximately normal
    to highlight rays. Solve for their common intersection in native pixels.
    """
    xy = np.array(approximate, dtype=float)
    x, y = np.rint(xy - radius * 1.25).astype(int)
    size = int(2.5 * radius)
    crop = image[y : y + size, x : x + size]
    if crop.shape[:2] != (size, size):
        raise ValueError("Lamp crop outside image")
    a = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY).astype(float)
    yy, xx = np.indices(a.shape)
    xx = xx + x
    yy = yy + y
    gy, gx = np.gradient(cv2.GaussianBlur(a, (3, 3), 0.5))
    g = np.hypot(gx, gy)
    gx = gx / (g + 0.001)
    gy = gy / (g + 0.001)
    for _ in range(4):
        d = np.hypot(xx - xy[0], yy - xy[1])
        mask = (d > radius * 0.25) & (d < radius * 0.77) & (g > 1)
        A = np.c_[gx[mask], gy[mask]]
        q = (xx * gx + yy * gy)[mask]
        keep = np.abs(A @ xy - q) < radius * 0.55
        if keep.sum() < 18 or np.linalg.cond(A[keep]) > 4:
            raise ValueError("Insufficient radial evidence")
        xy = np.linalg.lstsq(A[keep], q[keep], rcond=None)[0]
    if np.linalg.norm(xy - approximate) > radius * 0.35:
        raise ValueError("Unstable radial center")
    return np.round(xy, 2)
