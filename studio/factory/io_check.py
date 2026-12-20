"""Probe named exterior meshes directly from exported glTF, in mm."""

import bpy, json, struct, math, argparse, hashlib
import numpy as np
from pathlib import Path
from mathutils import Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree


def measure(dev, source):
    blob = source.read_bytes()
    n = struct.unpack_from("<I", blob, 12)[0]
    doc = json.loads(blob[20 : 20 + n])

    def data(i):
        acc = doc["accessors"][i]
        b = doc["bufferViews"][acc["bufferView"]]
        assert "byteStride" not in b
        offset = b.get("byteOffset", 0) + acc.get("byteOffset", 0) + 28 + n
        kind = {5121: "uint8", 5123: "uint16", 5125: "uint32", 5126: "float32"}[acc["componentType"]]
        count = acc["count"] * (3 if acc["type"] == "VEC3" else 1)
        return np.frombuffer(blob, dtype=kind, count=count, offset=offset).reshape((-1, 3))

    ids = {p["id"]: p for p in dev["parts"]}
    if dev["id"] == "rane-twelve-mkii" and any(
        n.get("name", "").startswith("under.") for n in doc["nodes"]
    ):
        from service_bays import under_parts
        from datum import Device

        ids.update({p["id"]: p for p in under_parts(Device(dev["id"]))})
    vertices = []
    tris = []
    owners = []
    surfaces = []
    centers = {}
    points = {}
    parts_tree = {}
    fixtures = {}
    labels = {}
    body = []
    anchors = {}

    def visit(i, parent, owner):
        node = doc["nodes"][i]
        name = node.get("name", "")
        if name in ids:
            owner = name
        if owner in ids and ids[owner]["face"] == "top":
            return
        rot = node.get("rotation", (0, 0, 0, 1))
        scale = (
            node.get("scale", (1, 1, 1)) if name not in ("Instrument", "Twin drive") else (1, 1, 1)
        )
        matrix = parent @ Matrix.LocRotScale(
            Vector(node.get("translation", (0, 0, 0))), Quaternion((rot[3], *rot[:3])), Vector(scale)
        )
        if name in ids:
            centers[name] = np.asarray(matrix.translation)
            anchors[name] = np.asarray(matrix)
        if "mesh" in node:
            for prim in doc["meshes"][node["mesh"]]["primitives"]:
                p = data(prim["attributes"]["POSITION"])
                m = np.asarray(matrix)
                v = p @ m[:3, :3].T + m[:3, 3]
                indices = data(prim["indices"]).astype("int64")
                owners.extend([owner] * len(indices))
                surfaces.extend([name] * len(indices))
                tris.extend((indices + len(vertices)).tolist())
                vertices.extend(v.tolist())
                if owner != "chassis":
                    points.setdefault(owner, []).append(v)
                    labels.setdefault(owner, []).append(name)
                    vset, faces = parts_tree.setdefault(owner, ([], []))
                    faces.extend((indices + len(vset)).tolist())
                    vset.extend(v.tolist())
                else:
                    body.append(v)
                    fixtures.setdefault(name, []).append(v)
        for j in node.get("children", []):
            visit(j, matrix, owner)

    for i in doc["scenes"][doc.get("scene", 0)]["nodes"]:
        origin = Matrix.Identity(4)
        if doc["nodes"][i].get("name") == "Twin drive":
            origin[1][3] = -dev["height"]
        visit(i, origin, "chassis")
    tree = BVHTree.FromPolygons(vertices, tris, all_triangles=True)
    results = []
    for key, p in ids.items():
        face = p["face"]
        if face == "top":
            continue
        o = centers[key]
        unit = np.array(
            {
                "underside": (0, 0, -1),
                "front": (0, 0, 1),
                "rear": (0, 0, -1),
                "left": (-1, 0, 0),
                "right": (1, 0, 0),
            }[face]
        )
        target = np.array([p["x"] - dev["width"] / 2, p["z"], p["y"] - dev["depth"] / 2])
        local = np.vstack(points[key]) - o
        u = abs(local[:, 2 if face in ["left", "right"] else 0])
        h = local @ unit
        rays = []
        obstacles = []
        # Keep the two oblique rings clear of longitudinal seams in the
        # tessellated cylinders. A nominal azimuth of zero falls on a shared
        # edge, which can produce a false BVH miss between coincident vertices.
        for angle in (0, 29, 58):
            for j in range(8 if angle else 1):
                lateral = np.cross([0, 1, 0], unit)
                t = (j + 0.292) * math.pi / 4
                direction = unit + math.tan(math.radians(angle)) * (
                    lateral * math.cos(t) + np.array([0, math.sin(t), 0])
                )
                pos, norm, ix, dist = tree.ray_cast(o + direction * 70, -direction)
                if ix is not None and owners[ix] != key:
                    obstacles.append(surfaces[ix])
                rays.append(owners[ix] if ix is not None else "empty")
        w = 2 * np.max(u)
        d = 2 * np.max(np.abs(local[:, 1]))
        over = max(w - p["w"], d - p["d"])
        results.append(
            {
                "id": key,
                "face": face,
                "style": p["style"],
                "type": p["type"],
                "w": p["w"],
                "d": p["d"],
                "spanX": round(float(w), 3),
                "spanZ": round(float(d), 3),
                "over": round(float(over), 3),
                "peak": round(float(max(h)), 3),
                "bottom": round(float(min(h)), 3),
                "datum": round(float(np.linalg.norm(target - o)), 4),
                "hits": rays.count(key),
                "normal": rays[0],
                "blocked": sorted(set(rays) - {key}),
                "occluders": sorted(set(obstacles)),
                "meshes": len(labels[key]),
                "direction": round(float(anchors[key][:3, 1] @ unit), 3),
            }
        )
    joints = []
    trees = {}
    spans = {}
    for key, cloud in points.items():
        a = np.vstack(cloud)
        spans[key] = a.min(axis=0), a.max(axis=0)
    for a, (lo, hi) in spans.items():
        for b, (lo2, hi2) in spans.items():
            if b <= a or ids[a]["face"] != ids[b]["face"]:
                continue
            penetration = np.minimum(hi, hi2) - np.maximum(lo, lo2)
            if min(penetration) < 0.001:
                continue
            for key in (a, b):
                if key not in trees:
                    trees[key] = BVHTree.FromPolygons(*parts_tree[key], all_triangles=True)
            crossing = trees[a].overlap(trees[b])
            if crossing:
                joints.append(
                    dict(a=a, b=b, spans=np.round(penetration, 3).tolist(), crossings=len(crossing))
                )
    volume = np.vstack(body)
    peaks = {
        key: round(float(np.vstack(cloud)[:, 1].max()), 2)
        for key, cloud in fixtures.items()
        if np.vstack(cloud)[:, 1].max() > 1.1
    }
    return {
        "id": dev["id"],
        "sha256": hashlib.sha256(blob).hexdigest(),
        "parts": results,
        "joints": joints,
        "peaks": peaks,
        "body": np.round(volume.max(axis=0) - volume.min(axis=0), 4).tolist(),
        "actualMinY": round(float(volume[:, 1].min()), 4),
        "deckHeight": dev["height"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", required=True, type=Path)
    parser.add_argument("--models", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--revised-performer", type=Path)
    parser.add_argument("device", nargs="*")
    args = parser.parse_args()
    out = []
    bad = 0
    for dev in json.loads(args.catalog.read_text())["devices"]:
        if args.device and dev["id"] not in args.device:
            continue
        model = args.models / (dev["id"] + ".glb")
        if dev["id"] == "rane-performer" and args.revised_performer:
            model = args.revised_performer
        result = measure(dev, model)
        out.append(result)
        blocked = sum(p["normal"] != p["id"] for p in result["parts"])
        print(dev["id"], len(result["parts"]), blocked, flush=True)
        bad += blocked + len(result["joints"])
    if set(args.device) - {d["id"] for d in out}:
        raise ValueError("Unknown device")
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(out, indent=2) + "\n")
    if args.strict and bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
