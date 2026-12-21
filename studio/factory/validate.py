"""Check the actual factory GLBs, their embedded maps and their detachable transforms."""

import csv, json, struct, sys, re, subprocess
from collections import Counter
from PIL import Image
from io import BytesIO
import numpy as np
from datum import Device, OUT, HERE, ORDER, slot

sys.path.insert(0, str(HERE.parent / "inspection"))
from geometry import Model


def verify(key):
    d = Device(key)
    path = OUT / "dist" / (key + ".glb")
    model = Model(path)
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 12)[0]
    gltf = json.loads(data[20 : 20 + n])
    for tex in gltf.get("images", []):
        raw = gltf["bufferViews"][tex["bufferView"]]
        idx = 28 + n + raw.get("byteOffset", 0)
        with Image.open(BytesIO(data[idx : idx + raw["byteLength"]])) as im:
            im.verify()
    nodes = gltf["nodes"]
    root = nodes[gltf["scenes"][0]["nodes"][0]]
    assert root["name"] == "Instrument"
    assert np.max(np.abs(np.array(root["scale"]) - 0.001)) < 1e-7
    children = {nodes[i]["name"]: nodes[i] for i in root["children"]}
    assert set(children) == {"Chassis"} | {q["id"] for face, q in d.ctrls}
    assert model.count["Plate"] == 1
    if key == "rane-twelve-mkii":
        from service_bays import under_parts

        actual = {node["name"] for node in nodes if node.get("name", "").startswith("under.")}
        assert actual == {row["id"] for row in d.body["underside"]["io"]}
        assert model.count["Recessed service bay"] == 1
        for part in under_parts(d):
            origin = model.origins[part["id"]]
            expected = [part["x"] - d.W / 2, part["z"], part["y"] - d.D / 2]
            assert np.linalg.norm(origin - expected) < 0.001
    if "rear_bay_mm" in d.m or key in ("cdj-3000", "cdj-3000x", "prime-2"):
        assert model.count["Rear apron"] == 1
        assert model.count["Lower tray"] == 1
    counts = Counter()
    offset = []
    for face, q in d.ctrls:
        name = q["id"]
        node = children[name]
        role = q["type"]
        assert model.count[name] == 1 and name in model.bounds, (key, name)
        assert node["extras"]["surface"] == face and node["extras"]["role"] == role
        parts = {nodes[i]["name"] for i in node["children"]}
        actual = model.origins[name].copy()
        if name == "deck.stylus_light" and key in ("plx-1000", "technics-sl-1200gr2"):
            moving = "Lamp:" + name
            assert moving in parts
            lamp = next(c for c in nodes if c.get("name") == moving)
            extras = lamp["extras"]
            assert extras["switch"] in children and extras["raised"]
            assert abs(extras["travelMm"] + q["h"] - q["h_up"]) < 0.001
            assert abs(model.bounds[moving][1][1] - q["h_up"]) < 0.001
        if key == "xdj-az" and (role == "performance_pad" or q.get("ring_h")):
            assert abs(model.bounds[name][1][1] - 2) < 0.001
            if q.get("ring_h"):
                cap = next(i for i in parts if i.startswith("Spun metal cap"))
                assert abs(model.bounds[cap][1][1] - 1.5) < 0.001
        if role in ("tonearm_dial", "tonearm_lock"):
            top = model.bounds[name][1][1]
            assert abs(top - q["h"]) < 0.001, (key, name, top, q["h"])
        if role == "headshell_stand":
            assert "Spare shell sleeve" in parts
            assert "Key seat floor" in parts
            assert model.bounds["Key seat floor"][1, 1] < -8
        if role.endswith("fader"):
            x, y, hor, width, length = slot(q)
            assert np.linalg.norm(actual[[0, 2]] - [x - d.W / 2, y - d.D / 2]) < 0.001, (key, name)
            assert "Cap:" + name in parts
            actual = model.origins["Cap:" + name]
            counts["sliders"] += 1
        if role in ("jog", "jog_wheel", "turntable_platter"):
            assert "Rotor:" + name in parts
            counts["rotors"] += 1
        if role == "display" or q.get("display_dia") and role in ("jog", "jog_wheel"):
            assert "Pixels:" + name in parts
        if "Pixels:" + name in parts:
            counts["pixels"] += 1
        if face == "top":
            err = actual[[0, 2]] - [q["x"] - d.W / 2, q["y"] - d.D / 2]
        elif face in ("front", "rear") and "face_y" in q:
            err = actual - [q["x"] - d.W / 2, q["z"] - d.H, q["face_y"] - d.D / 2]
        elif face in ("left", "right"):
            err = actual[[2, 1]] - [q["y"] - d.D / 2, q["z"] - d.H]
        else:
            err = actual[[0, 1]] - [q["x"] - d.W / 2, q["z"] - d.H]
        offset.append(np.linalg.norm(err))
    for led in (n for n in model.count if n.startswith("LED.mixer.")):
        assert re.fullmatch(r"LED\.mixer\.(?:ch[1-4]|main)_meter\.[01]\.\d+", led), (key, led)
        assert model.count[led] == 1
    if key == "rane-four":
        from rotor import verify as measure_wheels

        proof = measure_wheels()
        (OUT / "rotor-dimensions.json").write_text(json.dumps(proof, indent=2) + "\n")
        for label, modules in [
            ("deck_left.pad_display", 4),
            ("deck_right.pad_display", 4),
            ("mixer.fx_display", 1),
        ]:
            oled = next(node for node in nodes if node.get("name") == "Pixels:" + label)
            assert oled["extras"]["modules"] == modules
            assert oled["extras"]["pixelsPerModule"] == [128, 32]
            mesh = gltf["meshes"][oled["mesh"]]
            assert len(mesh["primitives"]) == 1
            prim = mesh["primitives"][0]
            assert gltf["accessors"][prim["attributes"]["TEXCOORD_0"]]["count"] == 4 * modules
    if key == "djm-s11":
        meters = {
            f"LED.mixer.{bank}.{i}"
            for bank in ("ch1_meter.0", "main_meter.0", "main_meter.1", "ch2_meter.0")
            for i in range(9)
        }
        assert meters == {q for q in model.count if q.startswith("LED.mixer.")}
        for n in (1, 2):
            key_name = f"mixer.fx_lever_{n}"
            assert "FX rocker " + key_name in model.children[key_name]
    if key in ("cdj-3000", "cdj-3000x"):
        assert "FX rocker transport.direction" in model.children["transport.direction"]
        assert model.count["Rotor:jog.wheel"] == 1
        assert model.count["Pixels:jog.wheel"] == 1
        assert model.count["Pixels:hood.display"] == 1
    assert max(offset) < 0.001, (key, max(offset))
    return dict(
        id=key,
        instances=len(d.ctrls),
        sliders=counts["sliders"],
        rotors=counts["rotors"],
        displays=counts["pixels"],
        materials=model.materials,
        images=model.images,
        triangles=model.triangles,
        width_mm=model.dimensions[0],
        depth_mm=model.dimensions[1],
        height_mm=model.dimensions[2],
        max_datum_delta_mm=round(float(max(offset)), 6),
        sha256=model.digest,
    )


if __name__ == "__main__":
    targets = sys.argv[1:] or ORDER
    records = [verify(k) for k in targets]
    subprocess.run(["node", str(HERE.parent / "lab" / "print-check.mjs"),
                    *(str(OUT / "dist" / (key + ".glb")) for key in targets)], check=True)
    if len(sys.argv) == 1:
        from rotor import audit_all

        wheels = audit_all()
        assert sum(len(x) for x in wheels.values()) == sum(row["rotors"] for row in records)
        with (OUT / "assembly-checks.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=records[0])
            writer.writeheader()
            writer.writerows(records)
    print(len(records), "GLBs passed")
    print(
        {
            k: sum(r[k] for r in records)
            for k in ("instances", "sliders", "rotors", "displays", "triangles")
        }
    )
    print("Max plan datum deviation:", max(x["max_datum_delta_mm"] for x in records))
