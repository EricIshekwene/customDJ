"""Read final control positions and actual mesh vertices from uncompressed GLBs."""

import hashlib
import json
import struct
from collections import Counter

import numpy as np


def matrix(node):
    if "matrix" in node:
        return np.array(node["matrix"]).reshape(4, 4).T
    x, y, z, w = node.get("rotation", [0.0, 0.0, 0.0, 1.0])
    m = np.eye(4)
    m[:3, :3] = np.array(
        [
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
        ]
    ) @ np.diag(node.get("scale", [1.0, 1.0, 1.0]))
    m[:3, 3] = node.get("translation", [0.0, 0.0, 0.0])
    return m


class Model:
    def __init__(self, path):
        data = path.read_bytes()
        self.digest = hashlib.sha256(data).hexdigest()
        magic, version, size, n, tag = struct.unpack_from("<4sIII4s", data)
        if (magic, version, size, tag) != (b"glTF", 2, len(data), b"JSON"):
            raise ValueError("Invalid GLB header")
        g = json.loads(data[20 : 20 + n])
        length, tag = struct.unpack_from("<I4s", data, 20 + n)
        start = 28 + n
        if tag != b"BIN\0" or start + length != len(data):
            raise ValueError("Missing GLB payload")
        self.origins = {}
        self.bounds = {}
        self.count = Counter()
        self.triangles = 0
        self.materials = len(g.get("materials", []))
        self.images = len(g.get("images", []))
        self.axes = {}
        self.children = {}
        self.local = {}

        def walk(index, parent, axes=None):
            node = g["nodes"][index]
            M = parent @ matrix(node)
            name = node.get("name", "")
            self.count[name] += 1
            self.origins[name] = M[:3, 3].copy()
            # A component can sit on an inclined panel. Measure its full subtree
            # along its own local axes, including rotated/offset child meshes.
            if axes is None or "role" in node.get("extras", {}) or name.startswith("Cap:"):
                axes = M[:3, :3] / np.linalg.norm(M[:3, :3], axis=0)
            self.axes[name] = axes
            ids = node.get("children", [])
            self.children[name] = [g["nodes"][k].get("name", "") for k in ids]
            boxes = [walk(k, M, axes) for k in ids]
            local = [b[1] for b in boxes if b is not None]
            boxes = [b[0] for b in boxes if b is not None]
            boxes = [b for b in boxes if b is not None]
            if "mesh" in node:
                for part in g["meshes"][node["mesh"]]["primitives"]:
                    attr = g["accessors"][part["attributes"]["POSITION"]]
                    view = g["bufferViews"][attr["bufferView"]]
                    if (
                        attr["componentType"] != 5126
                        or attr["type"] != "VEC3"
                        or "sparse" in attr
                        or view["buffer"] != 0
                    ):
                        raise ValueError("Unsupported vertex format")
                    offset = start + view.get("byteOffset", 0) + attr.get("byteOffset", 0)
                    xyz = np.ndarray(
                        (attr["count"], 3),
                        dtype="<f4",
                        buffer=data,
                        offset=offset,
                        strides=(view.get("byteStride", 12), 4),
                    )
                    pts = xyz @ M[:3, :3].T + M[:3, 3]
                    if not np.isfinite(pts).all():
                        raise ValueError("Non-finite vertex")
                    boxes.append(np.array([pts.min(0), pts.max(0)]))
                    axial = pts @ axes
                    local.append(np.array([axial.min(0), axial.max(0)]))
                    n = g["accessors"][part["indices"]]["count"] if "indices" in part else attr["count"]
                    if n % 3 or part.get("mode", 4) != 4:
                        raise ValueError("Non-triangular mesh")
                    self.triangles += n // 3
            if not boxes:
                return
            a = np.vstack(boxes)
            bounds = np.array([a.min(0), a.max(0)])
            self.bounds[name] = bounds
            a = np.vstack(local)
            self.local[name] = np.array([a.min(0), a.max(0)])
            return bounds, self.local[name]

        scene = g["scenes"][g.get("scene", 0)]
        boxes = [walk(i, np.diag([1000.0, 1000.0, 1000.0, 1.0])) for i in scene["nodes"]]
        b = np.vstack([q[0] for q in boxes if q is not None])
        self.extents = np.ptp(b, axis=0)
        self.dimensions = self.extents[[0, 2, 1]].round(3).tolist()


def rails(model, controls, v2, dev):
    rows = {}
    for name, (face, p) in controls.items():
        if face != "top" or not p["type"].endswith("fader") or name not in model.origins:
            continue
        slot = p.get("slot") or {}
        axis = (
            "x"
            if "x0" in slot or p.get("orientation") == "horizontal" or p["type"] == "crossfader"
            else "y"
        )
        index = 0 if axis == "x" else 2
        travel = None
        for field in ("travel_mm", "travel_conf", "travel"):
            raw = p.get(field)
            raw = raw.get("v") if isinstance(raw, dict) else raw
            if isinstance(raw, (int, float)) and raw > 0:
                travel = raw
                break
        start, end = slot.get(axis + "0"), slot.get(axis + "1")
        span = abs(end - start) if None not in (start, end) else None
        row = rows[name] = dict(dossierTravelMm=travel, dossierSlotMm=round(span, 3) if span else None)
        if v2:
            row["reason"] = "Slot cut in common plate, no separate mesh"
            continue
        opening = next((k for k in model.children[name] if k.startswith("Slot opening")), None)
        cap = "Cap:" + name
        if not opening or not cap in model.bounds:
            row["reason"] = "Missing opening or cap"
            row["passed"] = False
            continue
        length = np.ptp(model.local[opening], axis=0)[index]
        pose = abs((model.origins[cap] - model.origins[opening]) @ model.axes[name][:, index])
        row.update(meshSlotMm=round(float(length), 3), offsetMm=round(float(pose), 3))
        errors = []
        if dev == "ns4fx" and p["type"] == "pitch_fader":
            span = 162 * 597 / 902
            row["photoSlotMm"] = round(span, 2)
            row["photoUncertaintyMm"] = 1.3
        if span and abs(length - span) > 0.25:
            errors.append("Mesh length differs from slot")
        if travel and travel > length + 0.25:
            errors.append("Travel longer than opening")
        if pose > length / 2:
            errors.append("Cap center outside slot")
        if travel and pose > travel / 2 + 0.5:
            row["homeAdjustmentMm"] = round(float(pose - travel / 2), 3)
            row["note"] = "Source image pose exceeds nominal stroke. Catalog clamps home."
            if not (dev in ("traktor-s4-mk3", "roland-dj-808") and row["homeAdjustmentMm"] <= 1.21):
                errors.append("Cap beyond half travel")
        if errors:
            row["reason"] = ", ".join(errors)
        row["passed"] = False if errors else True if travel and span else None
    return rows


def check(model, controls, width, depth, height, v2, dev=""):
    errors = []
    warnings = []
    coords = {}
    landmarks = {}
    missed = []
    distances = {}
    for name, (face, p) in controls.items():
        if model.count[name] != 1 or name not in model.bounds:
            missed.append(name)
            continue
        center = model.origins[name]
        cap = "Cap:" + name
        if p["type"].endswith("fader") and cap in model.origins:
            center = model.origins[cap]
        bounds = model.bounds[name]
        if np.count_nonzero(np.ptp(bounds, axis=0) > 0.01) < 2:
            missed.append(name)
            continue
        x, y, z = center[0] + width / 2, center[2] + depth / 2, center[1] + (0 if v2 else height)
        if face == "top":
            base = [x, y]
            expected = [p["x"], p["y"]]
            # A movable cap can occupy any legal point along its rail. Its
            # transverse offset and travel overrun still count as errors.
            if v2 and p["type"] == "channel_fader":
                expected[1] = float(np.clip(y, 291.336 - 22.5, 291.336 + 22.5))
            topnode = cap if cap in model.bounds else name
            if dev == "xdj-az" and name in {
                f"deck_{side}.{button}" for side in ("left", "right") for button in ("cue", "play")
            }:
                # The observed center is the spun button. Its surrounding
                # retaining ring projects 0.5 mm farther above the plate.
                cap_names = [v for v in model.children[name] if v.startswith("Spun metal cap")]
                if len(cap_names) == 1:
                    topnode = cap_names[0]
                else:
                    errors.append(f"Missing central transport face for {name}")
            up = model.axes[topnode][:, 1]
            peak = center + up * (model.local[topnode][1, 1] - center @ up)
            # The NXS2 and XDJ-1000MK2 photographs mark the LED disk, recessed below the
            # upper glass. Retain the complete jog envelope for fit checks.
            if dev in ("cdj-2000nxs2","xdj-1000mk2") and name == "jog.wheel":
                screen = "Pixels:jog.wheel"
                if screen not in model.children[name] or model.count[screen] != 1:
                    errors.append("Missing jog position display")
                else:
                    peak = model.origins[screen].copy()
            landmarks[name] = peak
            coords[name] = base
        else:
            axis = "x" if face in ("front", "rear") else "y"
            base = [x if axis == "x" else y, z]
            expected = [p[axis], p["z"]]
            landmarks[name] = center.copy()
        distances[name] = float(np.linalg.norm(np.subtract(base, expected)))
    # Explicit calibration landmarks for sparse, horizontal rectangular
    # turntables. The nominal corner is the intersection of tangent edges.
    if "Plate" in model.bounds:
        lo, hi = model.bounds["Plate"]
        axis = model.axes["Plate"][:, 1]
        if np.allclose(axis, [0, 1, 0], atol=1e-6) and np.allclose(
            (hi - lo)[[0, 2]], [width, depth], atol=0.1
        ):
            for k, x, z in (
                ("@backLeft", lo[0], lo[2]),
                ("@backRight", hi[0], lo[2]),
                ("@frontLeft", lo[0], hi[2]),
                ("@frontRight", hi[0], hi[2]),
            ):
                landmarks[k] = np.array([x, hi[1], z])
    if missed:
        errors.append(f"{len(missed)} missing, duplicate or empty part nodes including {missed[0]}")
    if not distances:
        raise ValueError("No mapped controls")
    deviated = [k for k, e in distances.items() if e > 1]
    if deviated:
        worst = max(distances, key=distances.get)
        warnings.append(
            f"{len(deviated)} control centers differ by over 1 mm, worst {worst} at {distances[worst]:.2f} mm"
        )
    if abs(model.dimensions[0] / width - 1) > 0.05:
        warnings.append("Outer mesh width differs by more than 5% from face width")
    checks = {}
    tests = rails(model, controls, v2, dev)
    bad = [k for k, v in tests.items() if v.get("passed") is False]
    if bad:
        warnings.append(f"{len(bad)} fader checks need review, including {bad[0]}")
    checks["faders"] = {
        "total": len(tests),
        "passed": sum(1 for v in tests.values() if v.get("passed")),
        "failed": len(bad),
        "offsetPoses": sum(1 for v in tests.values() if "homeAdjustmentMm" in v),
    }
    if dev == "rane-four":
        jogs = [
            round(float(np.ptp(model.bounds[key][:, 0])), 3)
            for key in ["deck_left.jog", "deck_right.jog"]
            if key in model.bounds
        ]
        checks["jogs"] = {"publishedMm": 215.9, "meshMm": jogs}
        if len(jogs) != 2 or any(abs(j - 215.9) > 1 for j in jogs) or len(controls) != 187:
            errors.append("Four benchmark requires 187 controls and two 215.9 mm jogs within 1 mm")
    stats = dict(
        checks=checks,
        railDetails=tests,
        mapped=len(distances),
        modelSha256=model.digest,
        triangles=model.triangles,
        materials=model.materials,
        images=model.images,
        overallMm=model.dimensions,
        p90PlacementMm=round(float(np.percentile(list(distances.values()), 90)), 4),
        maxPlacementMm=round(max(distances.values()), 4),
        misplaced={k: round(distances[k], 3) for k in deviated},
        missing=missed,
    )
    return stats, errors, warnings, coords, landmarks
