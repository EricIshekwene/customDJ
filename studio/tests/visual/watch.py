"""Refresh completed contact sheets first, then measure their view crops."""

from pathlib import Path
import argparse, os, sys, time, json
from sheets import read, save, run as sheets
from scan import ROOT, inspect
from deltas import compare
import shutil


def remember(folder, prior, slug, next_hash):
    """Retain last complete sheets when the model revision changes."""
    index = folder / "index.json"
    if not index.is_file():
        return
    old = read(index)
    if old["model"] == next_hash:
        return
    dest = prior / slug
    dest.mkdir(exist_ok=True, parents=True)
    current = dest / "index.json"
    if current.is_file() and read(current)["model"] == old["model"]:
        return
    pages = [folder / f"{k:02}.jpg" for k in range(1, old["pages"] + 1)]
    if not all(p.is_file() for p in pages):
        return
    for src in [*pages, index]:
        shutil.copy2(src, dest / src.name)


def status(site, out, seen, refresh, prior):
    work = out / "runtime"
    work.mkdir(exist_ok=True, parents=True)
    devices = {d["id"]: d for d in read(site / "catalog.json")["devices"]}
    parts = {d["id"] + "/" + p["id"]: p for d in devices.values() for p in d["parts"]}
    all_models = {
        p.stem: p
        for folder in ("models", "examples")
        for p in (site / folder).glob("*.glb")
        if p.stem != "rig-layers"
    }
    notes = read(out / "notes.json") if (out / "notes.json").exists() else {}
    todo = []
    records = []
    catalog_time = (site / "catalog.json").stat().st_mtime_ns
    for slug, model in sorted(all_models.items()):
        record = {"id": slug, "status": "waiting"}
        records.append(record)
        folder = site / "angles" / slug
        v = folder / "visibility.json"
        m = folder / "views.json"
        if not m.exists() or not v.exists():
            continue
        stamp = (catalog_time, v.stat().st_mtime_ns, m.stat().st_mtime_ns, model.stat().st_mtime_ns)
        if seen.get(slug) != stamp:
            if prior:
                remember(out / slug, prior, slug, read(v)["sha256"])
            if not sheets(site, out, slug, parts):
                record["status"] = "render update pending"
                continue
            todo.append((slug, stamp))
        record["status"] = "current"
    for slug, stamp in todo:
        if inspect(site, out, slug, parts, devices, False):
            if prior:
                compare(out / slug, prior / slug)
            seen[slug] = stamp
    totals = {"models": 0, "images": 0, "parts": 0, "crops": 0, "pages": 0}
    for rec in records:
        slug = rec["id"]
        directory = out / slug
        if not (directory / "measurements.json").is_file() or rec["status"] != "current":
            continue
        stats = read(directory / "measurements.json")
        index = read(directory / "index.json")
        if index["model"] != stats["model"]:
            continue
        annotated = notes.get(slug, {})
        totals["models"] += 1
        totals["parts"] += stats["parts"]
        totals["images"] += stats["photos"]
        totals["crops"] += stats["visibleCrops"]
        totals["pages"] += index["pages"]
        rec.update(
            model=stats["model"],
            parts=stats["parts"],
            pages=index["pages"],
            visible=stats["visibleCrops"],
            flags=stats["counts"],
        )
        if annotated.get("model") == index["model"]:
            rec["manual"] = annotated["note"]
        offsets = [abs(q["homeDifferenceMm"]) for q in stats["rows"] if "homeDifferenceMm" in q]
        if offsets:
            rec["maxFaderMm"] = max(offsets)
        verdicts = [q for q in stats["rows"] if q["flags"]]
        lines = [
            f"# {slug} mounted parts",
            "",
            f"{stats['parts']} parts · {stats['photos']} rendered views · {stats['visibleCrops']} visible samples",
            "",
            " ".join(f"[{i:02}]({i:02}.jpg)" for i in range(1, index["pages"] + 1)),
            "",
        ]
        for tag, caption in (
            ("delta", "Earlier Cycles views"),
            ("material-delta", "Earlier unlit GLB colors"),
        ):
            file = directory / (tag + ".json")
            if file.is_file() and read(file).get("model") == index["model"]:
                lines.extend([f"[{caption}]({tag}.jpg)", ""])
        if rec.get("manual"):
            lines.extend([rec["manual"], ""])
        if offsets:
            lines.extend(
                [
                    f"The largest visible cap displacement from the catalog rest position is {max(offsets):g} mm.",
                    "",
                ]
            )
        if verdicts:
            lines.extend(["## Review candidates", ""])
            for row in verdicts:
                lines.append(f"- {row['number']:03} {row['id']} · " + ", ".join(row["flags"]))
        else:
            lines.append("No threshold crossings in the mounted-view checks.")
        lines.extend(["", f"Model fingerprint {stats['model']}", ""])
        write(directory / "FINDINGS.md", "\n".join(lines))
    save(out / "coverage.json", {"totals": totals, "assemblies": records})
    lines = [
        "# Mounted part inspection",
        "",
        f"{totals['models']} of {len(records)} assemblies · {totals['images']} camera views · {totals['parts']} placed parts · {totals['pages']} contact sheets",
        "",
        "Every part has a numbered row with its mounted, angled and alternate crops. Blue ticks indicate its bounds. Exposed pixel counts come from depth testing. An occluded crop can represent an intentionally nested component. The comparison checks for missing surfaces, color changes, sparse nearby print, silhouette displacement, contrast and fader placement. Flagged cases need visual review. The measurements cannot establish exact lettering or hardware fidelity.",
        "",
        "| Assembly | Parts | Pages | Flags | Visual observations |",
        "|---|---:|---:|---:|---|",
    ]
    for rec in records:
        slug = rec["id"]
        if "pages" in rec:
            lines.append(
                f"| [{slug}]({slug}/FINDINGS.md) | {rec['parts']} | {rec['pages']} | {sum(rec['flags'].values())} | {rec.get('manual', 'Review pending')} |"
            )
        else:
            lines.append(f"| {slug} | | | | {rec['status'].capitalize()} |")
    write(out / "VISUAL.md", "\n".join(lines) + "\n")
    if todo or refresh:
        print(totals, flush=True)


def write(path, text):
    if not path.exists() or path.read_text() != text:
        tmp = path.with_suffix(".part")
        tmp.write_text(text)
        tmp.replace(path)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--site", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--minutes", type=float, default=0)
    p.add_argument("--history", type=Path, help="Keep one previous revision of each set of sheets")
    args = p.parse_args()
    if args.history and args.history.resolve() == args.out.resolve():
        p.error("Use a separate directory for earlier sheets")
    os.environ.update(OUT=str(args.site.resolve().parent), SCR=str((args.out / "runtime").resolve()))
    sys.path.insert(0, str(ROOT / "lab"))
    seen = {}
    stop = time.monotonic() + 60 * args.minutes
    first = True
    while True:
        try:
            status(args.site, args.out, seen, first, args.history)
        except (json.JSONDecodeError, FileNotFoundError, KeyError) as exc:
            if args.minutes <= 0:
                raise
            print("Publish in progress", exc, flush=True)
        first = False
        if time.monotonic() >= stop:
            break
        time.sleep(20)
