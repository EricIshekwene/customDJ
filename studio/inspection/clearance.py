"""Independent GLB arc-clearance and printed panel obstruction checks."""

import argparse
import json
import struct
from pathlib import Path

import cv2
import numpy as np

import geometry
import grade
from parts import extents

BROWSE = {
    "prime-2": "mixer.browse",
    "denon-dj-prime-4": "mixer.browse",
    "prime-4-plus": "mixer.browse",
    "prime-go-plus": "browse.encoder",
    "sc-live-2": "screen_pod.browse",
    "sc-live-4": "screen_pod.browse",
    "sc6000-prime": "screen_panel.browse",
}


class Export:
    def __init__(self, path):
        self.model = geometry.Model(path)
        self.data = path.read_bytes()
        n = struct.unpack_from("<I", self.data, 12)[0]
        self.g = g = json.loads(self.data[20 : 20 + n])
        self.start = n + 28
        self.nodes = {}

        def walk(i, parent):
            item = g["nodes"][i]
            world = parent @ geometry.matrix(item)
            self.nodes[item.get("name")] = (item, world)
            for j in item.get("children", []):
                walk(j, world)

        for i in g["scenes"][g.get("scene", 0)]["nodes"]:
            walk(i, np.diag([1000.0, 1000.0, 1000.0, 1.0]))

    def read(self, idx):
        a = self.g["accessors"][idx]
        b = self.g["bufferViews"][a["bufferView"]]
        dt = np.dtype({5126: "<f4", 5125: "<u4", 5123: "<u2", 5121: "<u1"}[a["componentType"]])
        n = {"VEC3": 3, "SCALAR": 1}[a["type"]]
        return np.ndarray(
            (a["count"], n),
            dtype=dt,
            buffer=self.data,
            offset=self.start + b.get("byteOffset", 0) + a.get("byteOffset", 0),
            strides=(b.get("byteStride", n * dt.itemsize), dt.itemsize),
        )

    def triangles(self, label, ref):
        node, m = self.nodes[label]
        if "mesh" in node:
            for q in self.g["meshes"][node["mesh"]]["primitives"]:
                xyz = self.read(q["attributes"]["POSITION"])
                pts = (xyz @ m[:3, :3].T + m[:3, 3] - self.model.origins[ref]) @ self.model.axes[ref]
                ids = self.read(q["indices"]).reshape(-1, 3)
                yield pts[ids]
        for i in node.get("children", []):
            yield from self.triangles(self.g["nodes"][i]["name"], ref)

    def plate(self):
        for image in self.g.get("images", []):
            if image.get("name") == "Silkscreen • Plate":
                view = self.g["bufferViews"][image["bufferView"]]
                start = self.start + view.get("byteOffset", 0)
                return cv2.imdecode(
                    np.frombuffer(self.data, np.uint8, view["byteLength"], start), cv2.IMREAD_GRAYSCALE
                )


def cluster(export, dev):
    root = BROWSE[dev]
    m = export.model
    # Inspect all edges of every actual triangle, including cuts in tilted key pods.
    e = np.vstack(list(export.triangles(root, root)))
    radius = float(np.linalg.norm(e[:, :, [0, 2]], axis=2).max())
    result = dict(radiusMm=round(radius, 4), keys={})
    for k in ("back", "fwd", "load_left", "load_right"):
        name = root.partition(".")[0] + "." + k
        if name not in m.local:
            continue
        tris = np.vstack(list(export.triangles(name, root)))
        v = tris[:, :, [0, 2]]
        a = v.reshape(-1, 2)
        b = np.roll(v, -1, 1).reshape(-1, 2)
        u = b - a
        t = np.clip(-(a * u).sum(1) / np.maximum((u * u).sum(1), 1e-10), 0, 1)
        dist = np.linalg.norm(a + t[:, None] * u, axis=1)
        gap = float(dist.min() - radius)
        result["keys"][name] = dict(
            edgeCount=len(dist),
            minGapMm=round(gap, 4),
            bottomMm=round(float(tris[:, :, 1].min()), 3),
            topMm=round(float(tris[:, :, 1].max()), 3),
        )
    if len(result["keys"]) != (2 if dev == "sc6000-prime" else 4):
        raise ValueError("Missing key")
    return result


def print_check(export, d, threshold=110):
    plate = export.plate()
    if plate is None:
        return {}
    width, depth = d["top_panel"]["size_mm"]
    H, W = plate.shape
    m = export.model
    sx, sy = W / width, H / depth
    if abs(sx / sy - 1) > 0.05:
        return {}
    checks = {}
    for p in d["top_panel"]["controls"]:
        k = p["id"]
        if p["type"] not in ("encoder", "knob", "rotary_switch") or k not in m.local:
            continue
        if abs(float(m.origins[k][1])) > 1:
            continue
        r = 0.5 * max(extents(m, k, k)[v] for v in ["w", "d"])
        cx = (m.origins[k][0] + width / 2) * sx - 0.5
        cy = (m.origins[k][2] + depth / 2) * sy - 0.5
        u, v = round(cx), round(cy)
        w = round((r + 3) * sx)
        x0 = max(0, u - w)
        y0 = max(0, v - w)
        Y, X = np.where(plate[y0 : v + w + 1, x0 : u + w + 1] >= threshold)
        if len(X):
            gaps = np.hypot((X + x0 - cx) / sx, (Y + y0 - cy) / sy) - r
            checks[k] = dict(
                gapMm=round(float(gaps.min()), 3), hiddenPx=int(np.count_nonzero(gaps < -0.15))
            )
    return checks


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--models", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("ids", nargs="*")
    args = p.parse_args()
    result = {}
    for dev in args.ids or grade.read(grade.HERE / "dial-report.json")["scope"]:
        obj = Export(args.models / (dev + ".glb"))
        d = grade.read(grade.DATA / dev / "dossier.json")
        flags = print_check(obj, d)
        result[dev] = dict(
            sha256=obj.model.digest, ink=flags, covered=sum(v["hiddenPx"] >= 5 for v in flags.values())
        )
        if dev in BROWSE:
            result[dev]["cluster"] = cluster(obj, dev)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
