"""Opt-in material variants. Keep the exported mesh, images, scene and animation payloads byte-identical."""

import argparse
import copy
import hashlib
import json
import struct
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unpack(data):
    magic, version, size, n, chunk = struct.unpack_from("<4sIII4s", data)
    if (magic, version, size, chunk) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError("Expected binary glTF 2.0")
    return json.loads(data[20 : 20 + n]), data[20 + n :]


def pack(scene, tail):
    block = json.dumps(scene, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    block += b" " * (-len(block) % 4)
    return (
        struct.pack("<4sIII4s", b"glTF", 2, len(block) + len(tail) + 20, len(block), b"JSON")
        + block
        + tail
    )


def update(item, model):
    name = item["name"]
    p = item["pbrMetallicRoughness"]

    def extension(key, **values):
        item.setdefault("extensions", {}).setdefault("KHR_materials_" + key, {}).update(values)

    def finish(color, metal, rough):
        p.update(baseColorFactor=[*color, 1], metallicFactor=metal, roughnessFactor=rough)

    if name == "Silkscreen • Plate":
        finish([0.74, 0.74, 0.76], 0.13, 0.51)
        extension("specular", specularFactor=0.54)
    elif name in (
        "Silkscreen • PanelLeft",
        "Silkscreen • PanelRight",
        "Silkscreen • PanelMixer",
        "Silkscreen • PanelFaders",
    ):
        finish([0.89, 0.89, 0.90], 0.18, 0.52)
        extension("specular", specularFactor=0.81)
    elif name == "Satin record":
        finish([0.043, 0.043, 0.050], 0.69, 0.315)
    elif name == "Concentric cut • face":
        finish([0.044, 0.044, 0.051], 0.58, 0.46)
    elif name == "Machined • Cut acrylic":
        finish([0.0025, 0.0026, 0.0036], 0.025, 0.51)
        extension("specular", specularFactor=0.32)
    elif name == "Machined • Record edge":
        finish([0.0025, 0.0026, 0.0036], 0.025, 0.49)
        extension("specular", specularFactor=0.32)
    elif name == "Machined • Brushed nickel • lever":
        if model == "rane-four":
            finish([0.315, 0.32, 0.34], 0.91, 0.25)
        else:
            finish([0.6, 0.61, 0.66], 0.9, 0.275)
    elif name.startswith("Diffuser • RGB "):
        item["emissiveFactor"] = [1.0, 1.0, 1.0]
        extension("emissive_strength", emissiveStrength=2.65)
    elif name.startswith("Diffuser pad "):
        # No UVs are defined on the Performer pad. Preserve its material's
        # hue, limit the static lift and leave spatial variation to runtime.
        item["emissiveFactor"] = [round(0.84 * v + 0.15, 6) for v in p["baseColorFactor"][:3]]
    else:
        return False
    return True


def variant(source, out, model):
    if source.resolve() == out.resolve() or (out.exists() and source.samefile(out)):
        raise ValueError("Use a separate output location")
    data = source.read_bytes()
    scene, binary = unpack(data)
    revised = copy.deepcopy(scene)
    changes = []
    used = set(scene.get("extensionsUsed", []))
    for i, m in enumerate(revised["materials"]):
        if update(m, model):
            used.update(m.get("extensions", {}))
            changes.append(m["name"])
    diffuse = "Diffuser • RGB " if model == "rane-four" else "Diffuser pad "
    if sum(n.startswith(diffuse) for n in changes) != 8:
        raise ValueError("Unexpected diffuser set")
    revised["extensionsUsed"] = sorted(used)
    result = pack(revised, binary)
    confirmed, payload = unpack(result)
    for key in set(scene) | set(confirmed):
        if key not in ("materials", "extensionsUsed") and scene.get(key) != confirmed.get(key):
            raise ValueError(f"Unexpected changes to {key}")
    if binary != payload or len(confirmed["materials"]) != len(scene["materials"]):
        raise ValueError("Export payload changed")
    out.parent.mkdir(parents=True, exist_ok=True)
    temp = out.with_suffix(".partial")
    temp.write_bytes(result)
    temp.replace(out)
    return dict(
        sourceSha256=sha(data),
        variantSha256=sha(result),
        unchangedPayloadSha256=sha(binary),
        editedMaterials=changes,
    )


def metrics(sample):
    rows = {
        "plate": sample["plateY"],
        "padCenterMidEdge": sample["padY"],
        "padCenterMinusEdge": sample["centerToEdge"],
    }
    for side, disc, fader in zip(("left", "right"), sample["jogs"], sample["faders"], strict=True):
        for key in ("disc", "outer", "innerRim"):
            item = disc[key]
            tag = side + "." + key
            rows[tag + ".brightness"] = item["Y"]
            rows[tag + ".sectors"] = item["sectorY"]
            rows[tag + ".textureRms"] = [item["highPassRms"]]
        rows[side + ".pitch"] = fader["Y"]
    return rows


def compare(folder, baseline):
    manifest = json.loads((folder / "manifest.json").read_text())
    original = json.loads(baseline.read_text())
    preview = json.loads((folder / "surface.json").read_text())
    summary = {
        "description": "Single overhead Cycles lighting setup. These are image-space diagnostics from the same sources used for tuning.",
        "units": "Y′ in 8-bit sRGB codes. Each triple gives p05, p50 and p95 except padCenterMidEdge, which gives spatial medians.",
        "metrics": "Mean absolute error in the reported values. A positive change means a larger error.",
        "sampling": {
            "pixelsPerMm": 2,
            "sectors": 36,
            "discMm": [48, 85],
            "outerMm": [94, 104],
            "innerRimMm": [88, 93],
            "fineDetailGaussianSigmaMm": 1,
        },
        "models": {},
    }
    for model, record in manifest.items():
        orig = original[model]
        new = preview[model]
        if (
            orig["modelSha256"] != record["sourceSha256"]
            or new["modelSha256"] != record["variantSha256"]
        ):
            raise ValueError("Comparison files do not correspond to the rendered meshes")
        if sha((folder / (model + ".glb")).read_bytes()) != new["modelSha256"]:
            raise ValueError("Variant changed since the render")
        if orig["sourceSha256"] != new["sourceSha256"] or orig["sourceFinish"] != new["sourceFinish"]:
            raise ValueError("Source sample mismatch")
        if orig["profiles"] != new["profiles"]:
            raise ValueError("Side profile changed")
        reference = metrics(orig["sourceFinish"])
        before = metrics(orig["renderFinish"])
        after = metrics(new["renderFinish"])
        readings = {}
        for name, target in reference.items():

            def error(values):
                return round(
                    sum(abs(a - b) for a, b in zip(values, target, strict=True)) / len(target), 2
                )

            old = error(before[name])
            current = error(after[name])
            readings[name] = dict(
                reference=target,
                original=before[name],
                preview=after[name],
                originalError=old,
                previewError=current,
                errorChange=round(current - old, 2),
            )
        summary["models"][model] = dict(
            originalSha256=orig["modelSha256"],
            previewSha256=new["modelSha256"],
            sourceSha256=orig["sourceSha256"],
            unchangedPayloadSha256=record["unchangedPayloadSha256"],
            materialCount=len(record["editedMaterials"]),
            measurements=readings,
            ocrOutOfEight={
                name: [orig[name]["ocrHits"], new[name]["ocrHits"]] for name in ("render2", "render4")
            },
            profileChanged=False,
        )
    return summary


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--four", type=Path)
    p.add_argument("--twin", type=Path)
    p.add_argument(
        "--compare",
        type=Path,
        help="Read an existing baseline surface.json and compare with the rendered preview in --out",
    )
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    if a.compare:
        if a.four or a.twin:
            p.error("Run comparison separately after rendering the variants")
        (a.out / "comparison.json").write_text(
            json.dumps(compare(a.out, a.compare), ensure_ascii=False, indent=2) + "\n"
        )
        raise SystemExit(0)
    if not a.four or not a.twin:
        p.error("Both --four and --twin are required to generate previews")
    sources = {"rane-four": a.four, "rane-performer": a.twin}
    if any(f.resolve().parent == a.out.resolve() for f in sources.values()):
        p.error("Choose a separate folder for preview models")
    report = {key: variant(f, a.out / (key + ".glb"), key) for key, f in sources.items()}
    (a.out / "manifest.json").write_text(json.dumps(report, indent=2) + "\n")
