"""Write INDEX.md and index.json: one line per packet, read from the packets themselves.

python3 -I device-dossiers/packets/tools/index.py
"""

import json
from collections import Counter
from pathlib import Path

PACKETS = Path(__file__).resolve().parents[1]
MEASURED = ("pub", "3p", "drw", "photo")


def read(folder, name):
    return json.loads((folder / name).read_text(encoding="utf-8"))


def tags(value):
    """every tagged number in a piece"""
    if isinstance(value, dict):
        if "v" in value and "c" in value:
            yield value["c"]
            return
        value = value.values()
    elif not isinstance(value, list):
        return
    for item in value:
        yield from tags(item)


def row(folder):
    dossier, images = read(folder, "dossier.json"), read(folder, "images.json")["images"]
    parts, places = read(folder, "parts.json")["parts"], read(folder, "assembly.json")["instances"]
    cameras = read(folder, "references.json")
    count = Counter(t for p in parts for t in tags([p.get("size"), p.get("dims")]))
    known = sum(count[t] for t in MEASURED)
    faces = [dossier.get(f + "_panel") or {} for f in ("top", "front", "rear", "left", "right")]
    tests = [c.get("test_mm") or c.get("solve_mm") for c in cameras if c.get("test_mm") or c.get("solve_mm")]
    who = dossier["identity"]
    brand, model = who.get("brand") or "", who.get("model") or ""
    if model.lower().startswith(brand.lower() + " "):
        model = model[len(brand) + 1 :]
    return {
        "id": folder.name,
        "brand": brand,
        "model": model,
        "category": who.get("category"),
        "status": who.get("status"),
        "size_mm": dossier["top_panel"].get("size_mm"),
        "pieces": len(parts),
        "placed": len(places),
        "controls": sum(len(f.get("controls") or []) for f in faces),
        "numbers_measured": known,
        "numbers_estimated": sum(count.values()) - known,
        "pictures": len(images),
        "real_photos": sum(i.get("real") == "yes" for i in images),
        "cameras": len(cameras),
        "camera_error_mm": max(tests) if tests else None,
        "gaps": len(dossier.get("gaps") or []),
    }


def shared(folders):
    """maker's part number -> the pieces that carry it; the same number in two units is the same piece, so model it once"""
    found = {}
    for folder in folders:
        for part in read(folder, "parts.json")["parts"]:
            for number in filter(None, (part.get("maker_part_no") or "").split(", ")):
                found.setdefault(number, []).append((folder.name, part["id"], part["name"]))
    return {n: uses for n, uses in sorted(found.items()) if len({u[0] for u in uses}) > 1}


def main():
    rows = [row(p.parent) for p in sorted(PACKETS.glob("*/assembly.json"))]
    # checks.json: every packet was put together from its pieces and built once by the factory, without a change by hand
    checks = read(PACKETS, "checks.json") if (PACKETS / "checks.json").exists() else {}
    for r in rows:
        r["first_factory_build"] = checks.get(r["id"], {}).get("first_factory_build")
    (PACKETS / "index.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    head = (
        "| Packet | Unit | Pieces / placed | Controls | Numbers measured / estimated | Pictures (real photos) | Camera check | Gaps "
        "| First factory build |"
    )
    lines = [
        "# Packets",
        "",
        f"{len(rows)} devices are measured and wait for their model. `tools/index.py` writes this file; do not edit it by hand.",
        "Camera check: the largest error of the packet drawn over the maker's own angled pictures.",
        "First factory build: what `bash factory/build.sh <id>` does with the untouched packet (step 5 in `README.md`).",
        "",
        head,
        "|" + " --- |" * (head.count("|") - 1),
    ]
    for r in rows:
        error = f"{r['cameras']} pictures" if r["cameras"] else "none"
        if r["camera_error_mm"]:
            error += f", {r['camera_error_mm']:.2f} mm"
        lines.append(
            f"| [{r['id']}]({r['id']}/MODEL-BRIEF.md) | {r['brand']} {r['model']} | {r['pieces']} / {r['placed']} | {r['controls']} "
            f"| {r['numbers_measured']} / {r['numbers_estimated']} | {r['pictures']} ({r['real_photos']}) | {error} | {r['gaps']} "
            f"| {r['first_factory_build'] or 'not tried'} |"
        )
    same = shared([PACKETS / r["id"] for r in rows])
    if same:
        lines += [
            "",
            "## Pieces that several units share",
            "",
            "The maker's part number is the same, so model the piece once.",
            "",
        ]
        lines += ["| Part number | Piece | Units |", "| --- | --- | --- |"]
        lines += [f"| {n} | {u[0][2]} | {', '.join(f'{d} (`{p}`)' for d, p, _ in u)} |" for n, u in same.items()]
    (PACKETS / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(rows)} packets")


if __name__ == "__main__":
    main()
