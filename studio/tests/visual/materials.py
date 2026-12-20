"""Compare matched orthographic unlit GLB projections for complete stock coverage."""

import math, argparse, ctypes as ct, os, struct, json, sys, subprocess, hashlib
from pathlib import Path
import cv2 as cv
import numpy as np
from sheets import read
from deltas import diff, sheet

HERE = Path(__file__).resolve().parent


def build(work):
    work.mkdir(parents=True, exist_ok=True)
    cpp = HERE / "albedo.cpp"
    target = work / "albedo.so"
    if not target.exists() or target.stat().st_mtime < cpp.stat().st_mtime:
        subprocess.run(
            ["c++", "-std=c++17", "-fPIC", "-shared", "-O3", str(cpp), "-o", str(target)], check=True
        )
    paint = ct.CDLL(str(target)).paint
    paint.argtypes = [ct.c_int] * 3 + [ct.c_void_p, ct.c_int] + [ct.c_void_p] * 7
    paint.restype = None
    return paint


def maps(blob):
    n = struct.unpack_from("<I", blob, 12)[0]
    glb = json.loads(blob[20 : 20 + n])

    def view(i):
        bv = glb["bufferViews"][i]
        start = 28 + n + bv.get("byteOffset", 0)
        return memoryview(blob)[start : start + bv["byteLength"]]

    texcoords = []
    materials = []

    def visit(idx):
        node = glb["nodes"][idx]
        if "mesh" in node:
            for prim in glb["meshes"][node["mesh"]]["primitives"]:
                attrs = prim["attributes"]
                total = glb["accessors"][attrs["POSITION"]]["count"]
                if "TEXCOORD_0" in attrs:
                    a = glb["accessors"][attrs["TEXCOORD_0"]]
                    assert a["componentType"] == 5126
                    stride = glb["bufferViews"][a["bufferView"]].get("byteStride", 8)
                    texcoords.append(
                        np.ndarray(
                            (total, 2),
                            "<f4",
                            buffer=view(a["bufferView"]),
                            strides=(stride, 4),
                            offset=a.get("byteOffset", 0),
                        )
                    )
                else:
                    texcoords.append(np.zeros((total, 2), "f4"))
                nt = glb["accessors"][prim["indices"]]["count"] // 3 if "indices" in prim else total // 3
                materials.append(np.full(nt, prim.get("material", len(glb["materials"])), "i4"))
        for child in node.get("children", []):
            visit(child)

    for node in glb["scenes"][glb.get("scene", 0)]["nodes"]:
        visit(node)
    images = []
    meta = []
    offset = 0
    for m in [*glb["materials"], {}]:
        base = m.get("pbrMetallicRoughness", {})
        tint = base.get("baseColorFactor", [1] * 4)
        if "baseColorTexture" in base:
            t = glb["textures"][base["baseColorTexture"]["index"]]
            handle = glb["images"][t["source"]]["bufferView"]
            im = cv.cvtColor(
                cv.imdecode(np.frombuffer(view(handle), "u1"), cv.IMREAD_COLOR), cv.COLOR_BGR2RGB
            )
            if min(tint[:3]) < 1:
                for k in range(3):
                    im[:, :, k] = (im[:, :, k] * tint[k] ** 0.4545).astype("u1")
        else:
            im = np.array([int(255 * min(1, max(0, v)) ** 0.4545 + 0.5) for v in tint[:3]], "u1").reshape(
                (1, 1, 3)
            )
        meta.append((offset, im.shape[1], im.shape[0]))
        offset += im.size
        images.append(im.ravel())
    uv = np.ascontiguousarray(np.vstack(texcoords), dtype="f4")
    assert np.isfinite(uv).all()
    return uv, np.concatenate(materials), np.array(meta, "i4"), np.concatenate(images)


def render(model, parts, paint):
    import visibility

    v, idx, owners, ids, spans, names = visibility.capture(model, [p["id"] for p in parts])
    uv, materials, meta, atlas = maps(model)
    assert len(uv) == len(v) and len(materials) * 3 == len(idx)
    result = {}
    for face in dict.fromkeys(p["face"] for p in parts):
        # glTF to Blender coordinates have already been applied by capture().
        a = np.array(
            {
                "top": [[1, 0, 0], [0, -1, 0], [0, 0, 1]],
                "rear": [[-1, 0, 0], [0, 0, -1], [0, 1, 0]],
                "front": [[1, 0, 0], [0, 0, -1], [0, -1, 0]],
                "left": [[0, -1, 0], [0, 0, -1], [-1, 0, 0]],
                "right": [[0, 1, 0], [0, 0, -1], [1, 0, 0]],
            }[face],
            float,
        )
        projected = v @ a[:2].T
        density = 3.7
        lo, hi = projected.min(0) - 0.009, projected.max(0) + 0.009
        projected = (projected - lo) * density * 1000
        w, h = map(math.ceil, (hi - lo) * density * 1000)
        assert max(w, h) < 8000
        matrix = np.zeros((3, 4), "f8")
        matrix[:, :3] = a
        matrix[:2, 3] = -lo
        matrix[:2] *= density * 1000
        im = np.full((h, w, 3), 188, "u1")
        paint(
            w,
            h,
            len(v),
            v.ctypes.data,
            len(materials),
            idx.ctypes.data,
            uv.ctypes.data,
            materials.ctypes.data,
            meta.ctypes.data,
            atlas.ctypes.data,
            matrix.ctypes.data,
            im.ctypes.data,
        )
        for p in parts:
            if p["face"] != face:
                continue
            k = p["id"]
            pts = np.concatenate([projected[l:u] for l, u in spans[ids[k]]])
            left, top = np.floor(pts.min(0)).astype(int)
            right, bottom = np.ceil(pts.max(0)).astype(int)
            dx, dy = right - left, bottom - top
            gap = max(7 * density, 0.085 * min(dx, dy))
            scale = min(242 / (dx + gap * 2), 140 / (dy + gap * 2))
            center = (0.5 * (left + right), 0.5 * (top + bottom))
            x, y = center
            transform = np.array([[scale, 0, 121 - x * scale], [0, scale, 70 - y * scale]])
            result[k] = cv.warpAffine(
                im, transform, (242, 140), flags=cv.INTER_LINEAR, borderValue=(188, 188, 188)
            )
    return result


def run(device, site, out, before, paint):
    slug = device["id"]
    if slug == "rane-performer":
        return
    directory = out / slug
    directory.mkdir(parents=True, exist_ok=True)
    old = (before / (slug + ".glb")).read_bytes()
    new = (site / "models" / (slug + ".glb")).read_bytes()
    hashes = [hashlib.sha256(b).hexdigest() for b in [old, new]]
    file = directory / "material-delta.json"
    if file.exists() and file.stat().st_mtime > max(
        (HERE / f).stat().st_mtime for f in ["materials.py", "deltas.py", "albedo.cpp"]
    ):
        known = read(file)
        if [known["baseline"], known["model"]] == hashes:
            return
    a = render(old, device["parts"], paint)
    b = render(new, device["parts"], paint)
    frames = {k: (a[k], b[k]) for k in a}
    rows = []
    for n, p in enumerate(device["parts"], 1):
        k = p["id"]
        score, area, _ = diff(a[k], b[k])
        rows.append(dict(id=k, number=n, view=p["face"], area=area, score=score))
    sheet(
        directory,
        dict(id=slug, model=hashes[1]),
        dict(model=hashes[0]),
        rows,
        frames,
        "Orthographic GLB base colors, unlit",
        "material-delta",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--site", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--before", type=Path, required=True)
    p.add_argument("ids", nargs="*")
    args = p.parse_args()
    work = args.out / "runtime"
    os.environ.update(OUT=str(args.site.resolve().parent), SCR=str(work.resolve()))
    sys.path.insert(0, str(HERE.parents[1] / "lab"))
    paint = build(work)
    for device in read(args.site / "catalog.json")["devices"]:
        if args.ids and device["id"] not in args.ids:
            continue
        run(device, args.site, args.out, args.before, paint)
