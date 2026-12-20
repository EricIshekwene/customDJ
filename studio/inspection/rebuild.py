"""Rebuild the independently versioned V3 Performer, including cutouts and ink."""

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

from performer import HERE, MODEL, apply, read


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--tools", type=Path, required=True, help="Directory with cad/ and bp/ virtual environments"
    )
    parser.add_argument(
        "--out", type=Path, required=True, help="Isolated working directory outside the repository"
    )
    parser.add_argument("--renders", action="store_true")
    args = parser.parse_args()
    root = args.out.resolve()
    if (
        root.is_relative_to(HERE.parents[1])
        or (root / "model").is_symlink()
        or (root / "build").is_symlink()
    ):
        parser.error("Choose an isolated build directory")
    src = root / "model"
    out = root / "build"
    src.mkdir(parents=True, exist_ok=True)
    out.mkdir(exist_ok=True)
    offsets = read(HERE / "performer-offsets.json")
    measurements = apply(read(MODEL / "measurements.json"), offsets)
    for file in MODEL.iterdir():
        if file.suffix in (".py", ".json", ".cjs") and file.name != "measurements.json":
            shutil.copy2(file, src / file.name)
    (src / "measurements.json").write_text(json.dumps(measurements, indent=2) + "\n")
    (root / "assets").mkdir(exist_ok=True)
    shutil.copy2(MODEL.parent / "assets/BarlowCondensed-600.woff2", root / "assets")
    env = dict(
        os.environ,
        BUILD=str(out),
        NODE_PATH=str(MODEL.parent / "node_modules"),
        PYTHONDONTWRITEBYTECODE="1",
    )

    def run(*cmd):
        print("Running", *cmd, flush=True)
        subprocess.run(cmd, cwd=root, env=env, check=True)

    cad = args.tools.resolve() / "cad/bin/python"
    blender = args.tools.resolve() / "bp/bin/python"
    run(cad, "-u", "model/case.py")
    run(cad, "model/check_fit.py", out / "Enclosure.step", "--csv", out / "fit.csv")
    run(cad, "model/modules.py")
    run("node", MODEL / "ink.cjs")
    run(blender, "-u", "model/scene.py")
    run("python3", "model/metres.py")
    if args.renders:
        env["SAMPLES"] = "12"
        run(blender, "-u", "model/render.py", "overhead", "pads", "hero")
        env["SAMPLES"] = "24"
        run(blender, "-u", "model/render.py", "lens", "jog", "mixer", "faders")


if __name__ == "__main__":
    main()
