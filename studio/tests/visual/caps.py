"""Compare actual dimensions of printed GLB cap faces to embedded texture aspect."""

import argparse, struct, json, io
import numpy as np
from PIL import Image
from pathlib import Path


def inspect(path, ids):
    blob = path.read_bytes()
    n = struct.unpack_from("<I", blob, 12)[0]
    g = json.loads(blob[20 : 20 + n])

    def view(i):
        v = g["bufferViews"][i]
        start = 28 + n + v.get("byteOffset", 0)
        return memoryview(blob)[start : start + v["byteLength"]]

    def array(i):
        a = g["accessors"][i]
        b = g["bufferViews"][a["bufferView"]]
        assert a["componentType"] == 5126
        k = {"VEC3": 3, "VEC2": 2}[a["type"]]
        return np.ndarray(
            (a["count"], k),
            dtype="<f4",
            buffer=view(a["bufferView"]),
            offset=a.get("byteOffset", 0),
            strides=(b.get("byteStride", 4 * k), 4),
        )

    dims = {}
    for i, m in enumerate(g["materials"]):
        base = m.get("pbrMetallicRoughness", {})
        if "baseColorTexture" not in base:
            continue
        t = g["textures"][base["baseColorTexture"]["index"]]
        image = g["images"][t["source"]]
        size = Image.open(io.BytesIO(view(image["bufferView"]))).size
        if size == (128, 64) or m["name"].startswith(
            ("Cap •", "Status ", "Transport ", "Scale •", "Pad icon ", "FLX4 key ", "Radial face ")
        ):
            dims[i] = size

    def walk(i, key=None):
        node = g["nodes"][i]
        if node["name"] in ids:
            key = node["name"]
        if "mesh" in node:
            for prim in g["meshes"][node["mesh"]]["primitives"]:
                material = prim.get("material")
                if material not in dims:
                    continue
                attrs = prim["attributes"]
                v = array(attrs["POSITION"])
                uv = array(attrs["TEXCOORD_0"])
                top = np.isclose(v[:, 1], v[:, 1].max(), atol=0.0001)
                a = np.column_stack([uv[top], np.ones(top.sum())])
                coeff, res, rank, _ = np.linalg.lstsq(a, v[top], rcond=None)
                if rank < 3:
                    continue
                w, d = np.linalg.norm(coeff[:2], axis=1)
                tw, td = dims[material]
                deviation = (w / d) / (tw / td) - 1
                yield dict(
                    id=key,
                    material=g["materials"][material]["name"],
                    pixels=[tw, td],
                    face=[round(w, 3), round(d, 3)],
                    error=round(deviation, 4),
                    priority=bool(abs(deviation) > 0.2),
                )
        for child in node.get("children", []):
            yield from walk(child, key)

    for node in g["scenes"][g.get("scene", 0)]["nodes"]:
        yield from walk(node)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    rows = {}
    for device in json.loads((args.site / "catalog.json").read_text())["devices"]:
        key = device["id"]
        a = list(inspect(args.site / "models" / (key + ".glb"), {p["id"] for p in device["parts"]}))
        if a:
            rows[key] = a
    args.out.write_text(json.dumps(rows, indent=1))
    print("All", sum(map(len, rows.values())), len(rows), " ".join(rows))

    def report(test):
        affected = {k: sum(test(r) for r in v) for k, v in rows.items() if any(test(r) for r in v)}
        print(sum(affected.values()), len(affected), " ".join(affected))

    report(lambda r: r["pixels"] == [128, 64])
    report(lambda r: r["priority"])
