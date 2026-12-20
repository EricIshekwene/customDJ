"""Image-based spot checks of control positions, with no feedback from the model.

Candidate selection only uses the original catalogue coordinates and the
reference image. The model's actual node positions are used at test time.
The source frame can also be specified with hand-marked 3D correspondences.
"""

import math

import cv2
import numpy as np

cv2.setNumThreads(1)


def load(path, rotate=0):
    data = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    if data is None:
        raise ValueError("Cannot decode reference")
    if data.ndim != 3:
        raise ValueError("Unsupported channels")
    if data.shape[-1] == 4:
        alpha = data[:, :, 3:4].astype(np.float32) / 255
        data = (data[:, :, :3] * alpha + 255 * (1 - alpha)).astype("uint8")
    return np.ascontiguousarray(np.rot90(data, k=rotate))


def shape(p):
    size = p.get("dia") or p.get("diameter")
    if p["type"] in (
        "performance_pad",
        "button",
        "knob",
        "encoder",
        "rotary_switch",
        "ep_adaptor",
        "headshell_stand",
        "spindle",
        "tonearm_dial",
        "power_switch_knob",
        "target_light",
        "power_switch",
        "adaptor",
        "arm_base",
        "headshell_holder",
        "adapter",
        "tonearm_pivot",
    ):
        if size:
            return size, size, True
        if p.get("w") and p.get("d"):
            return p["w"], p["d"], False


def candidates(img):
    """Detect closed contours and retain only compact circles/rectangles."""
    mono = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    saturation = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[:, :, 1]
    edge = cv2.Canny(cv2.GaussianBlur(mono, (3, 3), 0.7), 15, 40)
    shapes = []
    for layer in [
        edge,
        cv2.morphologyEx(edge, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)),
        (saturation > 82).astype("uint8"),
        (saturation > 135).astype("uint8"),
        *[(mono > k).astype("uint8") for k in (18, 32, 65, 108, 150, 190)],
    ]:
        for c in cv2.findContours(layer, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)[0]:
            x, y, w, h = cv2.boundingRect(c)
            if w < 6 or h < 6 or w > 190 or h > 190:
                continue
            area = cv2.contourArea(c)
            fill = area / ((w - 1) * (h - 1))
            if not 0.57 < fill <= 1:
                continue
            moments = cv2.moments(c)
            px, py = moments["m10"] / area, moments["m01"] / area
            if abs(px - x - (w - 1) / 2) > max(1, 0.038 * w) or abs(py - y - (h - 1) / 2) > max(
                1, 0.038 * h
            ):
                continue
            circle = 4 * math.pi * area / cv2.arcLength(c, True) ** 2
            if not (circle > 0.60 or fill > 0.86):
                continue
            shapes.append((px, py, w, h, fill, circle))
    return np.array(shapes)


def top(im, width, depth, fixed, measured, ref):
    """Use a 2-parameter translation and one uniform scale. No shear or stretch."""
    scale = min(1, 1900 / max(im.shape[:2]))
    img = cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA) if scale < 1 else im
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mask = gray < ref.get("silhouette", 145)
    rows = mask.mean(1) > mask.mean(1).max() * 0.56
    left = np.median(mask[rows].argmax(1)) - 0.5
    right = img.shape[1] - np.median(mask[rows, ::-1].argmax(1)) - 0.5
    mm = (right - left) / width
    top = (np.nonzero(rows)[0][0] + np.nonzero(rows)[0][-1] - mm * depth) * 0.5
    if "bounds" in ref:
        left, top, right = [a * scale for a in ref["bounds"]]
        mm = (right - left) / width
    if "marks" in ref:
        factor = im.shape[1] / ref["markerWidth"]
        pairs = {
            k: ((np.array(measured[k]) * mm + [left, top]) / scale, (np.array(xy) + 0.5) * factor - 0.5)
            for k, xy in ref["marks"].items()
            if k in measured
        }
        support = np.ptp([v[1] for v in pairs.values()], axis=0) * scale / [width * mm, depth * mm]
        return pairs, dict(
            method="marked silhouette",
            pixelsPerMm=round(mm / scale, 5),
            calibration=0,
            eligible=len(ref["marks"]),
            span=np.round(support, 3).tolist(),
            _anchors=[],
        )
    pts = candidates(img)
    if not len(pts) or mm < 0.5:
        raise ValueError("No measurable contours")
    valid = {k: p for k, p in fixed.items() if shape(p)}
    keys = list(valid)
    design = np.array([[p["x"], p["y"]] for p in valid.values()])
    dims = np.array([shape(p) for p in valid.values()])
    search = []
    for i, (w, h, rnd) in enumerate(dims):
        size = pts[:, 2:4] / np.array([w * mm, h * mm])
        dr = np.linalg.norm(pts[:, :2] - design[i] * mm - [left, top], axis=1)
        ok = (dr < max(22, mm * 18)) & (size.min(1) > 0.68) & (size.max(1) < 1.25)
        ok &= np.abs(size[:, 0] - size[:, 1]) < 0.18
        if rnd:
            ok &= (pts[:, 5] > 0.67) & (pts[:, 4] < 0.935)
        else:
            ok &= pts[:, 4] > 0.72
        search.append(pts[ok])
    # The shift mode is seeded from coarse silhouette alignment. Fit with
    # alternate control IDs only. The rest are held out of the solve.
    fit_idx = set(range(0, len(keys), 2))
    origin = np.array([left, top])
    estimates = [q[:, :2] - design[i] * mm for i, q in enumerate(search) if len(q) and i in fit_idx]
    if not estimates:
        raise ValueError("Not enough calibration features")
    delta = np.vstack(estimates) - origin
    hist, xedges, yedges = np.histogram2d(delta[:, 0], delta[:, 1], bins=61, range=[[-30.5, 30.5]] * 2)
    x, y = np.unravel_index(cv2.GaussianBlur(hist, (9, 9), 1.8).argmax(), hist.shape)
    offset = origin + np.array([x - 30, y - 30])
    if "bounds" in ref:
        offset = origin
        fit_idx = set()
    for it in range(3):
        matches = {}
        for i, pool in enumerate(search):
            if not len(pool):
                continue
            size = pool[:, 2:4] / (dims[i, :2] * mm)
            dist = np.linalg.norm(pool[:, :2] - design[i] * mm - offset, axis=1)
            penalty = mm * (
                2 * np.linalg.norm(size - 1, axis=1) + np.abs(pool[:, 4] - (0.8 if dims[i, 2] else 1))
            )
            j = (dist + penalty).argmin()
            if dist[j] < max(5, mm * 4.0):
                matches[i] = pool[j, :2]
        if it == 2 or not fit_idx:
            break
        sample = list(fit_idx.intersection(matches))
        if len(sample) < 6:
            raise ValueError("Fewer than six calibration controls")
        A = design[sample]
        B = np.array([matches[i] for i in sample])
        good = np.linalg.norm(A * mm + offset - B, axis=1) < max(2.5, mm * 1.8)
        if np.count_nonzero(good) >= 6:
            A = A[good]
            B = B[good]
        center = A.mean(0)
        ratio = ((A - center) * (B - B.mean(0))).sum() / np.sum((A - center) ** 2)
        if abs(ratio / mm - 1) > 0.03:
            raise ValueError("Inconsistent scale")
        mm = ratio
        offset = B.mean(0) - center * mm
    seen = []
    pairs = {}
    fit = []
    for i, xy in matches.items():
        if any(math.dist(xy, w) < 3 for w in seen):
            continue
        seen.append(xy)
        if i in fit_idx:
            fit.append(keys[i])
            continue
        key = keys[i]
        if key not in measured:
            continue
        pairs[key] = ((np.array(measured[key][:2]) * mm + offset) / scale, xy / scale)
    if fit_idx and len(fit) < 6:
        raise ValueError("Insufficient calibration support")
    if len(pairs) < 6:
        raise ValueError("Fewer than six matched test controls")
    support = np.ptp([v[1] for v in pairs.values()], axis=0) * scale / [width * mm, depth * mm]
    return pairs, dict(
        pixelsPerMm=round(mm / scale, 5),
        calibration=len(fit),
        _origin=(offset / scale).tolist(),
        _anchors=fit,
        _candidates=[keys[i] for i in range(len(keys)) if i not in fit_idx],
        eligible=len(keys) - len(fit_idx),
        span=np.round(support, 3).tolist(),
        method="silhouette" if not fit_idx else "split contours",
    )


def assess(im, ref, pairs, extras):
    limit = 5 if ref["kind"] == "render" else 10
    errors = {k: math.dist(a, b) for k, (a, b) in pairs.items()}
    values = np.array(list(errors.values()))
    rms = float(np.sqrt(np.mean(values**2)))
    failures = []
    if len(pairs) < 6:
        failures.append("Fewer than six test points")
    if rms >= limit:
        failures.append(f"RMS at or above {limit} px")
    if extras.get("anchorRmsPx", 0) >= limit:
        failures.append(f"Calibration RMS at or above {limit} px")
    if "pixelsPerMm" in extras:
        mm = values / extras["pixelsPerMm"]
        if "pixelsPerMmY" in extras:
            mm = np.array(
                [
                    np.linalg.norm((q - p) / [extras["pixelsPerMm"], extras["pixelsPerMmY"]])
                    for p, q in pairs.values()
                ]
            )
        extras.update(
            p90mm=round(float(np.quantile(mm, 0.9)), 3), medianMm=round(float(np.median(mm)), 3)
        )
        if np.quantile(mm, 0.9) > 1:
            failures.append("Top p90 over 1 mm")
        if min(extras["span"]) < 0.30:
            failures.append("Coverage below 30% in width or depth")
        if len(pairs) < extras["eligible"] * 0.25:
            failures.append("Fewer than 25% of eligible test points matched")
    hardest = max(errors, key=errors.get)
    return dict(
        name=ref["name"],
        kind=ref["kind"],
        points=len(values),
        rmsPx=round(rms, 3),
        limitPx=limit,
        passed=not failures,
        failures=failures,
        size=list(im.shape[:2][::-1]),
        maxPx=round(errors[hardest], 3),
        worst=hardest,
        **extras,
    )


def mark(im, pairs, path):
    """Private inspection aid. Magenta is observed, lime is projected."""
    marked = im.copy()
    for pred, seen in pairs.values():
        cv2.circle(marked, tuple(np.rint(seen).astype(int)), 6, (215, 20, 250), 2)
        cv2.drawMarker(marked, tuple(np.rint(pred).astype(int)), (50, 255, 70), cv2.MARKER_CROSS, 14, 2)
    cv2.imwrite(str(path), marked)


def native_centers(im, ref):
    """Re-mark visible cap faces in native pixels. Keep every label and its split."""
    width, top = ref["frame"]
    offsets = ref["capFaceOffsetsPx"]
    if set(offsets) != set(ref["anchors"]) | set(ref["test"]):
        raise ValueError("Missing or unexpected cap annotation")
    measured = dict(ref, frame=[im.shape[1], 0], observations="native cap faces")
    for role in ("anchors", "test"):
        measured[role] = {}
        for k, xy in ref[role].items():
            offset = np.asarray(offsets[k], dtype=float)
            if offset.shape != (2,) or not np.all(np.isfinite(offset)):
                raise ValueError("Invalid cap annotation")
            uv = (np.array(xy) + [0.5, top + 0.5]) * im.shape[1] / width - 0.5 + offset
            if not np.all((uv >= 0) & (uv < np.array(im.shape[1::-1]))):
                raise ValueError("Cap annotation outside image")
            measured[role][k] = uv.tolist()
    return measured


def perspective(im, ref, landmarks):
    """Pinhole fit from at least six labeled anchors. Score different points."""
    H, W = im.shape[:2]
    width, offset = ref["frame"]

    def data(section):
        items = ref[section]
        if len(items) < 6:
            raise ValueError("Fewer than six landmarks")
        points = np.array([landmarks[k] for k in items], np.float64)
        pixels = (np.array(list(items.values()), np.float64) + [0.5, offset + 0.5]) * W / width - 0.5
        return points, pixels

    if set(ref["anchors"]).intersection(ref["test"]):
        raise ValueError("Calibration and test sets must be disjoint")
    xyz, uv = data("anchors")
    holdout, marks = data("test")

    def solve(f):
        K = np.array(
            [[f, 0.0, (W - 1) / 2], [0.0, f * ref.get("pixelAspect", 1), (H - 1) / 2], [0.0, 0.0, 1.0]]
        )
        ok, r, t = cv2.solvePnP(xyz, uv, K, None, flags=cv2.SOLVEPNP_SQPNP)
        if not ok:
            return math.inf, None
        r, t = cv2.solvePnPRefineLM(xyz, uv, K, None, r, t)

        def project(points):
            return cv2.projectPoints(points, r, t, K, None)[0].reshape(-1, 2)

        err = np.sqrt(np.mean(np.sum((project(xyz) - uv) ** 2, axis=1)))
        if np.min((xyz @ cv2.Rodrigues(r)[0].T + t.flatten())[:, 2]) <= 0:
            return math.inf, None
        return err, project

    f = min(np.geomspace(max(W, H) * 0.4, max(W, H) * 7, 68), key=lambda x: solve(x)[0])
    f = min(np.linspace(f * 0.96, f * 1.04, 21), key=lambda x: solve(x)[0])
    rms, P = solve(f)
    if P is None:
        raise ValueError("Could not register camera")
    pairs = {k: (pred, seen) for k, pred, seen in zip(ref["test"], P(holdout), marks)}
    return pairs, dict(
        _anchors=list(ref["anchors"]),
        method="held-out PnP",
        observations=ref.get("observations", "hand marked"),
        calibration=len(uv),
        anchorRmsPx=round(float(rms), 3),
        focalPx=round(float(f), 1),
        **({"pixelAspect": ref["pixelAspect"]} if "pixelAspect" in ref else {}),
    )


def details(ref, pairs, extras, controls, points, width, depth):
    extras.pop("_origin", None)
    anchors = set(extras.pop("_anchors", []))
    candidates = set(extras.pop("_candidates", pairs))
    if not anchors.isdisjoint(pairs):
        raise ValueError("Calibration point reused for evaluation")
    per = extras.get("pixelsPerMm")
    rows = {}
    for key, (p, q) in pairs.items():
        d = q - p
        row = rows[key] = dict(
            dxPx=round(float(d[0]), 3),
            dyPx=round(float(d[1]), 3),
            errorPx=round(float(np.linalg.norm(d)), 3),
        )
        if per:
            row["errorMm"] = round(float(np.linalg.norm(d / [per, extras.get("pixelsPerMmY", per)])), 3)
            if "measuredHeight" in ref and "pixelsPerMmY" not in extras:
                offset = ref["bounds"][1]
                adjusted = (q[1] - offset) * depth / ref["measuredHeight"] - (p[1] - offset) / per
                row["separateScaleMm"] = round(math.hypot(d[0] / per, adjusted), 3)
    if per:
        # Diagnostics only. Never substitute a refitted projection for the
        # registered, single-scale measurement used by the grade.
        def summary(keys):
            vec = np.array(
                [(pairs[k][1] - pairs[k][0]) / [per, extras.get("pixelsPerMmY", per)] for k in keys]
            )
            return dict(
                n=len(keys),
                dxMm=round(float(vec[:, 0].mean()), 3),
                dyMm=round(float(vec[:, 1].mean()), 3),
                p90mm=round(float(np.quantile(np.linalg.norm(vec, axis=1), 0.9)), 3),
            )

        by_type = {controls[k][1]["type"] for k in pairs}
        extras["groups"] = {
            s: summary([k for k in pairs if controls[k][1]["type"] == s]) for s in sorted(by_type)
        }
        if "bounds" in ref:
            # GLB peak centers include cap offset on sloping screens.
            origin = np.array(ref["bounds"][:2])
            delta = np.array(
                [
                    (obs - origin) / per - points[k][[0, 2]] - [width / 2, depth / 2]
                    for k, (_, obs) in pairs.items()
                ]
            )
            extras["capProjectionP90mm"] = round(
                float(np.quantile(np.linalg.norm(delta, axis=1), 0.9)), 3
            )
    if "measuredHeight" in ref and "pixelsPerMmY" not in extras:
        vals = np.array([v["separateScaleMm"] for v in rows.values()])
        extras["independentAxesDiagnostic"] = dict(
            predictedHeightPx=round(depth * per, 2),
            observedHeightPx=ref["measuredHeight"],
            meanMm=round(float(vals.mean()), 3),
            p90mm=round(float(np.quantile(vals, 0.9)), 3),
        )
    return dict(
        anchors=sorted(anchors),
        test=rows,
        unmatched=sorted(candidates - set(rows)),
        unassessed=sorted(set(controls) - candidates - anchors),
    )


def projection_diagnostic(im, ref, pairs, extras, points):
    """Compare fixed-scale plan error against a physically tilted camera.

    Use alternating, disjoint anchors/test points and keep the original score.
    This tests for relief or camera-pose errors, not independent new evidence.
    """
    if len(pairs) < 12:
        return None
    pp = extras["pixelsPerMm"]
    keys = list(pairs)
    coords = np.array([points[k] for k in keys])
    uv = np.array([pairs[k][1] for k in keys])
    angle = math.radians(ref.get("cameraPitchDeg", 0))
    z = coords[:, 2] * math.cos(angle) - coords[:, 1] * math.sin(angle)
    residual = uv / pp - np.column_stack((coords[:, 0], z))
    shift = np.median(residual[::2], axis=0)
    err = np.linalg.norm(residual[1::2] - shift, axis=1)
    result = dict(
        anchors=len(keys[::2]),
        test=len(keys[1::2]),
        cameraPitchDeg=ref.get("cameraPitchDeg", 0),
        fixedPitchP90mm=round(float(np.quantile(err, 0.9)), 3),
    )
    tests = {k: pairs[k][1] for k in keys[1::2]}
    anchor = {k: pairs[k][1] for k in keys[::2]}
    try:
        samples, fit = perspective(im, dict(frame=[im.shape[1], 0], anchors=anchor, test=tests), points)
    except (ValueError, cv2.error):
        return result
    values = [math.dist(p, q) / pp for p, q in samples.values()]
    result.update(
        cameraP90mm=round(float(np.quantile(values, 0.9)), 3),
        anchorRmsPx=fit["anchorRmsPx"],
        focalPx=fit["focalPx"],
    )
    return result


def register_top(im, ref, pairs, extras, points, depth):
    policy = ref.get("registration")
    pp = extras["pixelsPerMm"]
    details = extras.copy()
    if policy == "shell":
        # Same deck outline and axis scales used by the V2 survey. Use
        # silhouette edges only. No controls inform the registration.
        back = ref["bounds"][1]
        scale = ref["measuredHeight"] / depth
        details.update(method="independent shell axes", pixelsPerMmY=round(scale, 6))
        updated = {
            k: (np.array([a[0], back + (a[1] - back) * scale / pp]), b) for k, (a, b) in pairs.items()
        }
        return updated, details
    if policy not in ("pitch", "camera") or len(pairs) < 12:
        raise ValueError("Invalid optical registration")
    keys = list(pairs)
    train, test = keys[::2], keys[1::2]
    anchors = {k: pairs[k][1] for k in train}
    marks = {k: pairs[k][1] for k in test}
    details["_anchors"] = list(extras.get("_anchors", [])) + train
    details["_candidates"] = [k for k in extras.get("_candidates", keys) if k not in train]
    details["calibration"] = len(details["_anchors"])
    details["eligible"] = len(details["_candidates"])
    ratio = np.ptp(list(marks.values()), axis=0) / np.ptp([q for p, q in pairs.values()], axis=0)
    details["span"] = (ratio * extras["span"]).round(3).tolist()
    if policy == "pitch":
        angle = math.radians(ref["cameraPitchDeg"])

        def project(key):
            x, y, z = points[key]
            return np.array([x, z * math.cos(angle) - y * math.sin(angle)]) * pp

        shift = np.median([anchors[k] - project(k) for k in train], axis=0)
        delta = np.array([anchors[k] - project(k) - shift for k in train])
        rms = float(np.sqrt(np.mean(np.sum(delta * delta, axis=1))))
        details.update(
            method="known deck pitch", cameraPitchDeg=ref["cameraPitchDeg"], anchorRmsPx=round(rms, 3)
        )
        updated = {k: (project(k) + shift, b) for k, b in marks.items()}
    else:
        updated, fit = perspective(
            im, dict(frame=[im.shape[1], 0], anchors=anchors, test=marks), points
        )
        details.update(method="perspective top", anchorRmsPx=fit["anchorRmsPx"], focalPx=fit["focalPx"])
    return updated, details
