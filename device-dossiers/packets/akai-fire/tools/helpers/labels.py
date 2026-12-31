"""labels.py: what every collected picture shows (written after looking at each one); removes the two files that show something else"""

import json, os, fcntl

R = "/home/user/raw/akai-fire/"
L = {  # part of file name: (view, real, shows)
    "Fire-UserGuide-v1.0": (None, None, "User guide v1.0: top drawing p.4, rear drawing p.5, what each control does, sizes p.18"),
    "Alpha-Render-Top-V1": (
        "top",
        False,
        "maker render straight from above, 2048 px: whole top, printing, display on, keys lit in yellow, green, red",
    ),
    "Hero-Left-V1": ("angle", False, "maker render from the front left: top, front lettering, red lower half, knobs, mode lamps"),
    "Hero-Right-V3": (
        "angle",
        False,
        "maker render from the front right: top, front lettering FL STUDIO, red lower half, knobs, grid keys",
    ),
    "Render-Back-V1": ("rear", False, "maker render straight from the rear: USB-B socket, lock slot, five knobs, joint, feet"),
    "co_akai-fire-top": ("top", False, "maker picture straight from above, pads red, cyan, green, violet"),
    "co_akai-fire-rear": ("rear", False, "maker picture straight from the rear: USB-B socket, lock slot, feet"),
    "co_akai-fire-angle": ("angle", False, "maker picture from the front right"),
    "co_akai-fire-front": (
        "front",
        False,
        "maker picture straight from the front: lettering, joint, red lower half, feet, knobs",
    ),
    "sonovente_69853_1": ("angle", False, "maker picture from the front right, 1200 px"),
    "sonovente_69853_2": ("top", False, "maker picture straight from above, 1200 px"),
    "sonovente_69853_3": ("front", False, "maker picture straight from the front: lettering, feet, knobs"),
    "sonovente_69853_4": ("rear", False, "maker picture straight from the rear: USB-B, lock slot, feet"),
    "sonovente_69853_5": (
        "right",
        False,
        "maker picture straight on the right end: heights of keys, pads and knobs, joint, slope of the red lower half, feet",
    ),
    "sonovente_69853_6": ("angle", True, "unit in a studio with hands on pads and SELECT knob, left end and front"),
    "sonovente_66489_1": ("angle", True, "unit under a clear cover, from the front left"),
    "sonovente_66489_2": ("front", True, "unit under a clear cover, from the front and above"),
    "sonovente_66489_3": ("front", True, "unit under a clear cover, straight front: lettering, red lower half"),
    "sonovente_66489_4": ("left", True, "unit under a clear cover, left end: black upper and red lower half"),
    "sonovente_66489_5": ("rear", True, "unit under a clear cover, rear: USB-B socket and lock slot"),
    "xl_6924ca": ("top", False, "maker render straight from above, 1718 px, display on"),
    "xl_285826": ("angle", False, "maker picture from the front right, 1000 px"),
    "xl_1df838": ("front", False, "maker picture straight from the front, 700 px"),
    "xl_9a4b27": ("rear", False, "maker picture straight from the rear, 700 px"),
    "lg_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161815537": (
        "bottom",
        True,
        "whole underside of a used unit: red lower half, four round rubber feet, 14 screw wells, three labels, slanted lower edges",
    ),
    "lg_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161808435": (
        "front",
        True,
        "used unit switched off, from the front and above: colour of unlit pads, keys and lamps",
    ),
    "lg_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161755729": (
        "angle",
        True,
        "used unit with guide, safety booklet and USB cable",
    ),
    "lg_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_154214905": ("detail", True, "box of a used unit"),
    "md_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161815537": ("bottom", True, "the underside, small copy"),
    "md_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_161808435": (
        "front",
        True,
        "used unit from the front and above, small copy",
    ),
    "md_3_fe31953ffe86cae9c493c572f7981f51_PXL_20261221_154214905": ("detail", True, "box, small copy"),
    "bonedo_AKAI_Fire_Bild_01": (
        "angle",
        True,
        "test unit from the front left, 4200 px: every knob, key, pad, lamp, print, display and the front lettering",
    ),
    "bonedo_AKAI_Fire_Bild_03": ("front", True, "test unit from the front and above, lit"),
    "bonedo_AKAI_Fire_Bild_04": (
        "rear",
        True,
        "test unit from the rear and above: USB plug in its socket, lock slot, knobs, slanted red lower half",
    ),
    "bonedo_AKAI_FIRE_FL_STUDIO": ("top", False, "maker picture straight from above, 1260 px"),
    "bonedo_Fire_angle_web": ("angle", False, "maker picture from the front right, 1260 px"),
    "bonedo_Fire_studio_angle": ("angle", True, "unit on a studio desk beside a laptop, USB cable plugged in"),
    "Bild_02_Interface": ("angle", True, "test unit from the front left, close, lit pads"),
    "Bild_05_Lieferumfang": ("top", True, "test unit switched off with USB cable, guide, safety booklet and software card"),
    "Bild_06_Step": ("detail", True, "left two thirds of the top, close: knobs, mode lamps, display, pads, mute keys, printing"),
    "Bild_07_Note": ("detail", True, "pads, track lamps, mute keys and lower keys, close, NOTE lit"),
    "Bild_08_Drum": ("detail", True, "pads lit blue and cyan, track lamps, lower keys, close, DRUM lit"),
    "futurecdn_": (
        "top",
        True,
        "review photo straight from above, 1200 px, display with the start picture, all four mode lamps lit",
    ),
    "archive_AKAI": ("angle", False, "maker picture from the front right, 894 px"),
    "digitaldjtips_Akai-Pro-Fire": ("angle", False, "maker picture from the front right, 1204 px"),
    "nitrocdn_Fire-Performance": ("top", False, "maker render from above beside the software window, performance mode colours"),
    "nitrocdn_Multi": ("top", True, "four units side by side from above, lit"),
    "pcdn_3Fire": (
        "top",
        False,
        "maker picture from above, 2018 px, step mode: STEP yellow, PLAY green, RECORD red, PATTERN and GRID red (red frames were added by the magazine)",
    ),
    "pcdn_4Fire": ("top", False, "maker render from above, 1551 px, note mode: NOTE yellow, PATTERN/SONG green"),
    "pcdn_5Fire": ("top", False, "maker render from above, drum mode: DRUM yellow"),
    "pcdn_6Fire": ("top", False, "maker render from above, performance mode: PERFORM yellow, two mode lamps lit"),
    "pcdn_7Fire": ("top", True, "four units side by side from above, 3840 px, lit"),
    "pcdn_akai-fire-flstudio": ("top", True, "unit on a wooden desk, a hand turns SELECT, USB plug at the rear"),
    "pcdn_akai-fire-front-rear": (
        "front",
        False,
        "maker renders straight from the front and straight from the rear in one picture, 1500 px",
    ),
    "pcdn_akai-fire-header1": ("angle", True, "unit on a studio desk from the front left, front lettering"),
    "imageflux_20261209_150143": ("detail", True, "what is in the box: guide, software card, safety sheets, USB cable"),
    "imageflux_20261209_151304": ("detail", True, "box, front"),
    "imageflux_20261209_151315": ("detail", True, "box, rear"),
    "renoise_1a2963": ("detail", True, "upper right part close: display, PATTERN and BROWSER keys lit red, SELECT knob"),
    "renoise_f43795": ("top", True, "lit unit in the dark: pads, amber lower keys, display, red PATTERN and BROWSER keys"),
    "marktplaats_0131d54f": ("angle", True, "unit under a clear cover"),
    "marktplaats_09e08a5b": (
        "detail",
        True,
        "front left corner of an unlit unit, very close: keys, mute keys, track lamps, pads, knobs, front lettering, joint, red lower half",
    ),
    "marktplaats_0cb09693": ("top", True, "used unit with its USB cable (ferrite bead)"),
    "marktplaats_17cfbee0": ("detail", True, "box of a used unit, top side"),
    "marktplaats_27cc6aa5": ("angle", True, "used unit on a wooden table, unlit"),
    "marktplaats_2c10745b": ("top", True, "used unit with box, guide and cards"),
    "marktplaats_2d13b91c": ("top", True, "used unit from above, 1600 px, unlit"),
    "marktplaats_40de9bab": ("top", True, "used unit from above, turned, unlit"),
    "marktplaats_43ed6357": ("top", True, "used unit with cable and box"),
    "marktplaats_59fd1027": ("top", True, "right three quarters of an unlit unit from the front and above"),
    "marktplaats_63ca3ad9": ("front", True, "used unit in front of its box with cable and guide"),
    "marktplaats_7c111dd1": ("top", True, "used unit from above, turned, cable plugged in"),
    "marktplaats_933f62e5": ("detail", True, "box of a used unit"),
    "marktplaats_9dda8a71": ("detail", True, "four unlit pads and the front edge, very close: shape of the pads, black mark"),
    "marktplaats_a14cafbd": ("angle", True, "used unit from the front left with cable and guide, unlit"),
    "marktplaats_a2a955f8": ("top", True, "unit starting up, pads violet to blue, display with the start picture"),
    "marktplaats_a54caba1": ("top", True, "right three quarters of an unlit unit, close"),
    "marktplaats_a9a56810": (
        "detail",
        True,
        "front right corner of an unlit unit, very close: keys, pads, knobs, FL STUDIO lettering, joint, red lower half",
    ),
    "marktplaats_c251054f": (
        "top",
        True,
        "all lamps on: pads white and red, lower keys amber, mute rings green, PATTERN, BROWSER and GRID keys red",
    ),
    "marktplaats_d15a70f4": ("detail", True, "USB cable A to B with ferrite bead"),
    "marktplaats_ea848045": ("top", True, "used unit from above, turned, unlit"),
    "marktplaats_eea05d0b": ("top", True, "unit starting up, pads yellow to violet, DRUM red, PERFORM and SHIFT amber"),
    "marktplaats_ffc1d8d8": (
        "top",
        True,
        "all lamps on, 1600 px: pads white and red, lower keys amber, mute rings green, PATTERN, BROWSER and GRID keys red",
    ),
}
DROP = {"marktplaats_16950587": "an advert of the market place", "bastler_Reversy": "a Novation Launchpad Mini"}
with open(R + "sources.json.lock", "w") as door:
    fcntl.flock(door, fcntl.LOCK_EX)
    S = json.load(open(R + "sources.json"))
    keep = []
    used = set()
    for s in S:
        f = s.get("file") or ""
        d = next((k for k in DROP if k in f), None)
        if d:
            p = R + f
            if os.path.exists(p):
                os.remove(p)
            print("removed", f, "(" + DROP[d] + ")")
            continue
        k = next((k for k in L if k in f), None)
        if k:
            s["view"], s["real"], s["shows"] = L[k][0], {True: "yes", False: "no", None: None}[L[k][1]], L[k][2]
            used.add(k)
        else:
            print("NO LABEL", f)
        keep.append(s)
    json.dump(keep, open(R + "sources.json.tmp", "w"), indent=1, ensure_ascii=False)
    os.replace(R + "sources.json.tmp", R + "sources.json")
print(len(keep), "kept;", "labels without a file:", sorted(set(L) - used))
