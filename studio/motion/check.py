"""Verify the native projects against their masters and the encoded frame sequences."""

from pathlib import Path
import argparse, hashlib, json, os, subprocess, math
import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("MOTION_OUT", HERE / ".build")).resolve()
FRAMES = 156
FPS = 24
CUTS = [1, 29, 57, 95, 125]


def shade(obj):
    return obj.material_slots[0].material.node_tree.nodes


def native(name, root):
    motor = name == "performer"
    master = Path(
        os.environ.get(
            name.upper(),
            ROOT.parent
            / (
                "inspection/performer/build/Twin.blend"
                if motor
                else "factory/build/rane-four/rane-four.blend"
            ),
        )
    )
    bpy.ops.wm.open_mainfile(filepath=str(root / (name + ".blend")))
    s = bpy.context.scene
    assert s["sourceSHA256"] == hashlib.sha256(master.read_bytes()).hexdigest(), "Native master changed"
    assert s.render.fps == FPS and s.frame_end == FRAMES and s.frame_start == 1
    assert sorted(x.frame for x in s.timeline_markers) == CUTS
    assert all(img.source != "FILE" or img.packed_file for img in bpy.data.images)
    assert not bpy.data.libraries
    o = bpy.data.objects
    full = []
    for ob in o:
        if ob.type == "MESH" and ob.name != "Sweep":
            pts = np.array([tuple(v) for v in ob.bound_box])
            full.append(pts @ np.array(ob.matrix_world)[:3, :3].T + np.array(ob.matrix_world)[:3, 3])
    vertices = np.concatenate(full, axis=0)
    wheel_names = ["Rotor.L", "Rotor.R"] if motor else ["Rotor:deck_left.jog", "Rotor:deck_right.jog"]
    screens = [
        o[n]
        for n in (["LCD.L", "LCD.R"] if motor else ["Pixels:deck_left.jog", "Pixels:deck_right.jog"])
    ]
    at_rest = [np.array(obj.matrix_world) for obj in screens]
    cap = o["mixer.crossfader" if motor else "Cap:mixer.crossfader"]
    channel = [o[("" if motor else "Cap:") + f"mixer.fader_ch{i}"] for i in [1, 2]]
    lights = [
        shade(obj)["Principled BSDF"].inputs["Emission Strength"]
        for obj in o
        if obj.name.startswith("LED.mixer.")
    ]
    assert len(lights) == 48
    for screen in screens:
        assert screen.parent.name not in wheel_names
        assert "LCD Frame" in shade(screen)
    lens = o["Lens.L" if motor else "Cover glass • deck_left.jog"]
    assert shade(lens)["Principled BSDF"].inputs["Transmission Weight"].default_value > 0.98
    targets = []
    for key in [f"deck_left.{'start_stop' if motor else 'play'}", "deck_left.pad_2"]:
        targets.append(
            next(
                obj
                for obj in o[key].children
                if obj.name.startswith(("Transport cap", "Actuator", "Pad membrane", "Silicone pad"))
            )
        )
    hdr = [obj.location.z for obj in targets]
    shifts = []
    power = []
    crops = []
    turns = []
    press = []
    graph = bpy.context.evaluated_depsgraph_get()
    take = json.loads((root / "take.json").read_text())
    for f in range(1, FRAMES + 1):
        s.frame_set(f)
        marker = max((x for x in s.timeline_markers if x.frame <= f), key=lambda x: x.frame)
        assert marker.camera == s.camera
        if f < 29 or f >= 125:
            P = s.camera.calc_matrix_camera(graph, x=1280, y=720)
            vp = np.array(P @ s.camera.matrix_world.inverted())
            v = vertices @ vp[:, :3].T + vp[:, 3]
            # A conservative bound, including hidden support parts.
            ndc = v[:, :2] / v[:, 3:4]
            crops.append((1 - float(np.max(abs(ndc)))) * 0.5)
        for i, side in enumerate("LR"):
            rot = o[wheel_names[i]].rotation_euler.z
            assert abs(rot + take[side][f - 1]["rotor"]) < 1e-5
            assert np.max(abs(np.array(screens[i].matrix_world) - at_rest[i])) < 1e-5
            offset = shade(screens[i])["LCD Frame"].inputs[2].default_value
            expected = ((f - 1) % 13 / 13, 1 - ((f - 1) // 13 + 1) / 12)
            assert abs(offset[0] - expected[0]) < 1e-5 and abs(offset[1] - expected[1]) < 1e-5
        turns.append(-o[wheel_names[0]].rotation_euler.z)
        press.append([z - obj.location.z for z, obj in zip(hdr, targets)])
        shifts.append(
            [cap.location.x] + [obj.location.y + (102.886 if motor else 0) for obj in channel]
        )
        power.append(sum(p.default_value for p in lights))
    press = np.array(press)
    assert min(crops) > 0.015, (name, min(crops))
    assert np.max(abs(np.array(shifts))) < 22.501
    assert all(np.ptp(shifts, axis=0) > 20)
    assert np.argmax(press[:, 0]) + 1 == 35 and np.argmax(press[:, 1]) + 1 == 48
    assert np.ptp(power) > 2
    rpm = 60 * FPS * np.diff(turns) / (2 * math.pi)
    if motor:
        assert np.max(abs(rpm[39:] - 100 / 3)) < 0.002
    else:
        assert min(rpm) < 0 < max(rpm) and max(abs(rpm[90:])) == 0
    return dict(
        sourceSHA256=s["sourceSHA256"],
        frames=FRAMES,
        fps=FPS,
        cuts=CUTS,
        packedImages=sum(bool(im.packed_file) for im in bpy.data.images),
        fullViewMinMarginPercent=round(100 * min(crops), 2),
        actuationMm=np.max(press, axis=0).round(3).tolist(),
        travelMm=np.ptp(shifts, axis=0).round(3).tolist(),
        platter=s["transport"],
        lensThicknessMm=round(lens.dimensions.z, 3),
        meterCells=len(lights),
    )


def video(name, root):
    filename = root / (name + ".mp4")
    probe = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(filename)]
        )
    )["streams"]
    assert len(probe) == 1 and probe[0]["codec_name"] == "h264" and probe[0]["pix_fmt"] == "yuv420p"
    info = probe[0]
    assert (
        info["color_range"] == "tv"
        and info["color_space"] == "bt709"
        and info["color_transfer"] == "bt709"
        and info["color_primaries"] == "bt709"
    )
    data = filename.read_bytes()
    assert 0 < data.find(b"moov") < data.find(b"mdat")
    assert int(info["nb_frames"]) == FRAMES and info["r_frame_rate"] == f"{FPS}/1"
    assert abs(float(info["duration"]) - FRAMES / FPS) < 1e-6
    assert info["width"] * 9 == info["height"] * 16 and info["width"] >= 1280
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(filename),
            "-vf",
            "scale=256:144",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    pixels = np.frombuffer(raw, np.uint8).astype(np.float32).reshape(FRAMES, 144, 256)
    assert np.all(pixels.mean(axis=(1, 2)) > 8)
    delta = np.abs(np.diff(pixels, axis=0)).mean(axis=(1, 2))
    cuts = sorted((np.argsort(delta)[-4:] + 2).tolist())
    assert cuts == CUTS[1:], (cuts, delta.max())
    assert delta.min() > 0.02
    return dict(
        codec=info["codec_name"],
        pixelFormat=info["pix_fmt"],
        colorSpace=info["color_space"],
        fastStart=True,
        seconds=float(info["duration"]),
        width=info["width"],
        height=info["height"],
        frames=len(pixels),
        SHA256=hashlib.sha256(filename.read_bytes()).hexdigest(),
        detectedCuts=cuts,
        minFrameDifference=round(float(delta.min()), 3),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("names", nargs="+", choices=["performer", "four"])
    p.add_argument("--video", action="store_true")
    args = p.parse_args()
    for variant in args.names:
        root = ROOT / variant
        metrics = native(variant, root)
        if args.video:
            metrics["video"] = video(variant, root)
        out = json.dumps(metrics, indent=2)
        print(variant, out)
        (root / "motion-check.json").write_text(out + "\n")
