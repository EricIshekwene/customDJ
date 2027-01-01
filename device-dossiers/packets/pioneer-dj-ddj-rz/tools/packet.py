"""Pioneer DJ DDJ-RZ packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Starts from the finished DDJ-SZ2 packet: the DDJ-RZ's own line drawings (its manual, pages 6 and 7) show the same case and the same places for
every shared control. What is different is measured on those drawings and on the maker's own DDJ-RZ pictures."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import tagged
from derive import Derived

ID = "pioneer-dj-ddj-rz"
P = Derived("pioneer-dj-ddj-sz2", ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT, sister="DDJ-SZ2")

# ==== 1. SOURCES
M = "manual/pioneer_ddj-rz.pdf"
P.source(
    "Z6",
    M,
    page=6,
    title="DDJ-RZ operating instructions p.6: line drawing of the left deck with browser and effect keys",
    tag="drw",
    tol=0.1,
)
P.source("Z7", M, page=7, title="DDJ-RZ operating instructions p.7: line drawing of the mixer", tag="drw", tol=0.1)
P.source("Z11", M, page=11, title="DDJ-RZ operating instructions p.11: specifications")
P.source("ZSM", "service/DDJRZ.pdf", title="DDJ-RZ service parts list with exploded views", kind="manual")
B = "photo/bonedo_PioneerDJ_DDJRZ-"
E = "-2048x1204.jpg"
for k, f, t in (
    ("ZTOP", "photo/pioneerdj_ddj-rz_1.png", "Maker picture of the DDJ-RZ, straight from above, 3087 px"),
    ("ZREAR", "photo/pioneerdj_ddj-rz_2.png", "Maker photo of the DDJ-RZ, straight from the rear, 5391 px"),
    ("ZFRONT", "photo/pioneerdj_ddj-rz_3.png", "Maker photo of the DDJ-RZ, from the front and above"),
    ("ZLEFT", "photo/pioneerdj_ddj-rz_5.png", "Maker photo of the DDJ-RZ, lit, from the front, right end seen"),
    ("ZRIGHT", "photo/pioneerdj_ddj-rz_4.png", "Maker photo of the DDJ-RZ, lit, second angle"),
    ("ZR_REAR", B + "7" + E, "Real unit, test photo: rear"),
    ("ZR_FRONT", B + "2" + E, "Real unit, test photo: front wall"),
    ("ZR_DECK", B + "4" + E, "Real unit, test photo: right deck from above, not lit"),
    ("ZR_JOG", B + "5" + E, "Real unit, test photo: right jog and right end"),
    ("ZR_PADS", B + "6" + E, "Real unit, test photo: pads, sequencer and loop keys"),
    ("ZR_USB", B + "8" + E, "Real unit, test photo: USB keys, switches, FX keys, channel numbers"),
    ("ZR_FX2", B + "9" + E, "Real unit, test photo: SLIP keys and needle search"),
    ("ZR_OSC", B + "11" + E, "Real unit, test photo: sampler keys and knobs"),
    ("ZR_MIX", B + "12" + E, "Real unit, test photo: upper mixer with the small MIC EQ knobs"),
    ("ZR_COLOR", B + "13" + E, "Real unit, test photo: colour knobs and faders"),
    ("ZR_XF", B + "15" + E, "Real unit, test photo: faders and crossfader"),
):
    P.source(k, f, title=t, tag="photo", tol=0.3)
f2 = lambda v: round(float(v), 2)
DX = 558.0
TD, TM = P.drawing("work/deck.json", "Z6"), P.drawing("work/mixer.json", "Z7")

# ==== 2. WHAT IT IS
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-RZ",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2015, "Z11", "shown in September 2015 together with the DDJ-RX"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
P.bodyd["published"] = tagged(
    dict(
        width_mm=pub(870, "Z11"),
        depth_mm=pub(419.5, "Z11", "includes 3.6 mm of rear sockets and 5.9 mm of the front knob"),
        height_mm=pub(98.4, "Z11", "desk to the top of the knob pointers"),
        weight_kg=pub(10.7, "Z11"),
    )
)
P.specs = dict(P.specs, weight_kg=10.7, software="rekordbox dj")
JW = TD["F1107"]
P.check("width of the GRID frame against the DDJ-SZ, each from its own drawing", JW.w, 21.6, "Z6", 0.5)
P.check("overall height, desk to knob pointer", 98.43, 98.4, "Z11", 0.5)
P.check("depth with the rear sockets and the front knob", 409.94 + 3.6 + 5.9, 419.5, "Z11", 0.2)

# ==== 3. PIECES THAT LOOK DIFFERENT
BLACK, WHT, INK, TAGC, GRY = "#19191a", "#f4f4f4", "#161615", "#b0b0b0", "#9a9a9a"
RED, FXB, ORA, YEL, LILA, GRN = "#ff2a1f", "#1f9dff", "#ff9a3a", "#c6d81e", "#6a4cf0", "#17d98a"
P.relook(
    "tempo_cap",
    BLACK,
    "satin black, white line",
    "plastic (est)",
    cap=dict(color=BLACK, finish="satin black"),
    see=[("ZR_JOG", "black cap"), ("ZTOP", "plan")],
)
P.relook(
    "fader_cap",
    BLACK,
    "satin black, white line over the top and down both ends",
    "plastic; white insert",
    cap=dict(color=BLACK, finish="satin black"),
    see=[("ZR_XF", "black caps and crossfader"), ("ZR_COLOR", "black caps")],
)
P.relook(
    "knob_browse",
    "#1c1c1d",
    "gloss black, ribbed side, spun dark top, no bar",
    "plastic (est)",
    look=dict(style="encoder fluted", cap_color="#2b2b2c", body_color="#1c1c1d"),
    see=[("ZLEFT", "black dial"), ("ZTOP", "from above")],
)
P.relook(
    "jog_rim",
    "#232324",
    "satin black",
    "plastic",
    look=dict(top_color="#77797c", rim_color="#232324"),
    see=[("ZR_JOG", "black rim with hollows"), ("ZLEFT", "lit"), ("ZR_DECK", "from above")],
)
P.relook(
    "jog_plate",
    "#77797c",
    "spun: circular hairlines with bright fan highlights, dark metal tone",
    see=[("ZR_DECK", "not lit"), ("ZTOP", "from above")],
)
P.relook("jog_light", light="#1f8dff", see=[("ZTOP", "lit"), ("ZLEFT", "lit")])
P.relook("key_on", light=FXB, see=[("ZTOP", "lit blue"), ("ZR_FX2", "not lit")])
P.relook("key_assign", light=FXB, see=[("ZTOP", "lit blue"), ("ZR_USB", "not lit")])
P.relook(
    "key_usb",
    "black top",
    "gloss black print on a clear moulding",
    light="#b6e000",
    look=dict(style="framed"),
    material="clear plastic, printed top",
    see=[("ZTOP", "lit"), ("ZR_USB", "not lit")],
    detail=["When off, the sides and the edge are milky white, the lettering light grey."],
)
P.relook(
    "key_cue_mix",
    "black top",
    "gloss black print on a clear moulding",
    light=ORA,
    look=dict(style="framed"),
    material="clear plastic, printed top",
    see=[("ZTOP", "lit"), ("ZR_COLOR", "not lit")],
    detail=["When off, the sides and the edge are milky white, the lettering light grey."],
)
P.relook("key_osc", light=YEL, see=[("ZTOP", "lit"), ("ZR_OSC", "not lit")])
P.relook("key_autoloop", light=ORA, see=[("ZTOP", "lit"), ("ZR_PADS", "not lit")])
P.relook("key_colorfx", see=[("ZR_COLOR", "not lit")])
for s in ("deck_left", "deck_right"):
    for n, l in (("mode_hot_cue", "#f4f4ff"), ("mode_roll", "#2f86ff"), ("mode_slicer", GRN), ("mode_sampler", LILA)):
        P.change(f"{s}.{n}", light=l)
P.relook(
    "key_mode",
    look={},
    see=[("ZTOP", "lit"), ("ZR_PADS", "not lit")],
    detail=[
        "HOT CUE lights white, PAD FX 1 blue, SLICER green, SAMPLER violet.",
        "When off, the sides and the edge are milky white, the lettering light grey.",
    ],
)
both = lambda *n: [f"{s}.{k}" for s in ("deck_left", "deck_right") for k in n]
P.split("key_loop", "key_param", "PARAMETER key", both("param_left", "param_right"))
DARK = dict(finish="satin black with a red sign that lights", material="plastic, lit sign", where="the sign only")


def dark(part, *see):
    P.relook(
        part,
        "#1a1a1b",
        DARK["finish"],
        DARK["material"],
        light=RED,
        see=see,
        detail=["Only the sign lights; the key itself stays black."]
        + (["It stands in a sunk well with a sloping, bright-edged frame."] if "well_depth" in P.parts[part]["dims"] else []),
    )
    P.parts[part]["light"]["where"] = DARK["where"]
    P.relook(part, look=dict(style="rubber"))


dark("key_param", ("ZTOP", "lit"), ("ZR_PADS", "not lit"))
dark("key_panel", ("ZTOP", "lit"), ("ZR_FX2", "not lit"))
dark("key_back", ("ZTOP", "BACK and LOAD"))
dark("key_lock", ("ZTOP", "lit"), ("ZR_JOG", "not lit"))
dark("key_flip", ("ZTOP", "both keys"), ("ZR_PADS", "not lit"))
dark("key_quantize", ("ZTOP", "red dot"), ("ZR_PADS", "not lit"))
P.relook("key_loop", light=ORA, see=[("ZTOP", "lit"), ("ZR_PADS", "not lit")])
# sizes that its own drawing shows for the keys in wells
k, face, well, floor = TD["F90"], TD["F825"], TD["F826"], TD["F824"]
for p in ("key_panel", "key_back", "key_lock"):
    P.resize(p, w=k.w, d=k.h)
    P.parts[p]["dims"].update(
        print_w=face.w,
        print_d=face.h,
        opening_w=well.w,
        opening_d=well.h,
        well_floor_w=floor.w,
        well_floor_d=floor.h,
        opening_corner_r=well.r,
        key_hole_w=drw(k.w + 0.5, "Z6", "key and its gap", 0.4),
        key_hole_d=drw(k.h + 0.5, "Z6", "key and its gap", 0.4),
    )
    P.relook(p, look=dict(hole=dict(w=f2(well.w), d=f2(well.h))), see=[("Z6", "plan")])
P.parts["key_panel"]["name"] = "FX PANEL, SLIP REVERSE and SLIP key"
P.parts["key_back"]["name"] = "BACK and LOAD key"
P.parts["key_lock"]["name"] = "MASTER TEMPO key"
P.parts["key_flip"]["name"] = "SEQUENCER OVERDUB and START key"
P.parts["key_slot"]["name"] = "CAPTURE key"
P.parts["key_osc"]["name"] = "OSC SAMPLER key"
for s in ("deck_left", "deck_right"):
    P.change(f"{s}.load_prepare", light="#1fb4ff", style="framed")
    P.change(f"{s}.back", light=None)
    P.change(f"{s}.flip_start", light="#f4f4f4")
    P.change(f"{s}.censor", name="Slip reverse", cap_text="—", cap_icon=None, label="SLIP REVERSE", sublabel="REVERSE")
    P.change(f"{s}.slip", cap_text="—", label="SLIP", sublabel="VINYL")
    P.change(f"{s}.back", cap_text="BACK", label=None, sublabel="AREA")
    P.change(f"{s}.load_prepare", name="Load", cap_text="LOAD", label="INST. DOUBLES", sublabel="RELATED TRACKS")
    P.change(f"{s}.browse", label=None, sublabel="TAG TRACK")
    P.change(f"{s}.stop_time", name="Vinyl speed adjust", label="VINYL SPEED ADJUST TOUCH / BRAKE")
    P.change(f"{s}.key_lock", name="Master tempo", label="MASTER TEMPO")
    P.change(f"{s}.beats", name="Release FX, turn for time, push for mode", label="RELEASE FX", sublabel="TIME / MODE")
    P.change(f"{s}.flip_rec", name="Sequencer overdub", label="OVERDUB", sublabel="SAVE", group_label="SEQUENCER")
    P.change(f"{s}.flip_start", name="Sequencer start", label="START", sublabel="SLOT", group_label="SEQUENCER")
    P.change(f"{s}.flip_slot", name="Capture", label="CAPTURE", sublabel="SLICER CAPTURE")
    P.change(f"{s}.sync", sublabel="MASTER")
    P.change(f"{s}.auto_loop", name="Auto beat loop", cap_text="AUTO BEAT LOOP", sublabel="ACTIVE LOOP")
    P.change(f"{s}.loop_in", sublabel="RE-TRIGGER")
    P.change(f"{s}.play", sublabel=None)
    for n in ("loop_half", "loop_double"):
        P.change(f"{s}.{n}", sublabel="LOOP MOVE", group_label="BEAT")
    P.change(f"{s}.mode_hot_cue", sublabel="BEAT JUMP")
    P.change(f"{s}.mode_roll", name="Pad FX 1 mode", cap_text="PAD FX 1", sublabel="PAD FX 2")
    P.change(f"{s}.mode_sampler", sublabel="VELOCITY SAMPLER")
P.change("deck_left.panel", name="FX panel", cap_text="—", label="FX PANEL", sublabel="SAMPLER PANEL / WAKE UP")


# ==== 4. NEW CONTROLS
def key(id, name, o, w, d, q, light, text_lit, refs, style="framed", detail=()):
    g = P.parts["key_loop"]
    P.part(
        id,
        name,
        "button",
        dict(w=w, d=d, h=g["size"]["h"], corner_r=est(0.6, "read by eye", 0.3)),
        dims=dict(opening_w=o.w, opening_d=o.h, top_bevel=g["dims"]["top_bevel"], print_w=q.w, print_d=q.h),
        look=dict(type="button", style=style, hole=dict(w=f2(o.w), d=f2(o.h)), **({"light": light} if light else {})),
        material="clear plastic, printed top" if style == "framed" else "plastic, lit sign",
        colour="black top" if style == "framed" else "#1a1a1b",
        finish="gloss black print on a clear moulding" if style == "framed" else "satin black with a sign that lights",
        light=dict(colour=light, where=text_lit),
        motion=dict(g["motion"]),
        refs=refs,
        detail=list(detail) + ["Height as the other keys of the same deck."],
        build=["Rounded box with a small bevel.", "Opening a little larger all round."],
    )


for s in ("deck_left", "deck_right"):
    P.drop(f"{s}.key_up", f"{s}.key_down", f"{s}.fx_tap")
key(
    "key_grid",
    "GRID ADJUST and GRID SLIDE key",
    TD["F26"],
    drw(14.2, "Z6", "key inside the drawn opening", 0.2),
    drw(7.8, "Z6", "key inside the drawn opening", 0.2),
    TD["F28"],
    RED,
    "the sign only",
    [("Z6", "plan"), ("ZTOP", "lit"), ("ZLEFT", "lit")],
    "rubber",
)
key(
    "key_beat",
    "BEAT left and right key",
    TD["F816"],
    drw(11.65, "Z6", "as the field printed in front of it", 0.3),
    drw(7.92, "Z6", "as the ON keys beside it", 0.2),
    TD["F88"],
    FXB,
    "sides, edge and arrow",
    [("Z6", "plan"), ("ZTOP", "lit blue"), ("ZLEFT", "lit blue")],
    detail=["Both keys stand in one opening with a dark bridge 3.2 mm wide between them."],
)
P.relook("key_beat", look=dict(hole=dict(w=14.0, d=8.95)))
P.parts["key_beat"]["dims"].update(opening_w=drw(14.0, "Z6", "half of the opening both keys share", 0.4))
for s, dx in (("deck_left", 0), ("deck_right", DX)):
    for n, fid, nm, lab, sub, ref in (
        ("grid_adjust", "F26", "Grid adjust", "ADJUST", "1/2X", 31),
        ("grid_slide", "F29", "Grid slide", "SLIDE", "2X", 30),
    ):
        P.put(
            "key_grid",
            f"{s}.{n}",
            (TD[fid].x + dx, TD[fid].y),
            s,
            nm,
            cap_text="—",
            label=lab,
            sublabel=sub,
            group_label="GRID",
            manual_ref=f"deck {ref}",
        )
    for n, fid, nm, sub, ic in (
        ("beat_left", "F88", "Beat, shorter", "AUTO", "arrow_left"),
        ("beat_right", "F89", "Beat, longer", "TAP", "arrow_right"),
    ):
        P.put(
            "key_beat",
            f"{s}.{n}",
            (TD[fid].x + dx, TD[fid].y),
            s,
            nm,
            cap_icon=ic,
            sublabel=sub,
            group_label="BEAT",
            manual_ref="effect 4",
        )
P.drop("mixer.mic_hi", "mixer.mic_low")
t = P.parts["knob_small"]
sk = TM["F5679"]
KS = [[6.5, 1.2], [6.5, 2.2], [5.2, 2.7], [4.6, 15.2], [4.1, 15.7], [0, 15.7]]
P.part(
    "knob_mic_eq",
    "Small MIC EQ knob",
    "knob",
    dict(
        dia=sk.w,
        h=HMIC if "HMIC" in globals() else photo(15.7, "ZR_MIX", "about four fifths of the big knob beside it", 1.0),
        top_dia=est(8.6, "seen on the photo beside the big knob", 0.8),
    ),
    dims=dict(
        skirt_h0=est(1.2, "as the big knobs", 0.5),
        pointer_w=TM["F5716"].w,
        pointer_len=TM["F5716"].h,
        flutes=drw(11, "Z7", "as drawn, none at the pointer", 1),
        opening_dia=est(7.0, "hole for the shaft, hidden under the skirt", 1),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#101011", body_color="#101011", ribs=12),
    profile=dict(kind="revolve", rz=KS, base="top face", c="est", src="ZR_MIX", tol=0.8),
    material="plastic",
    colour="#101011",
    finish="gloss black, white bar",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "Z7", "end marks", 3)),
    refs=[("Z7", "plan"), ("ZR_MIX", "beside the big knobs"), ("ZTOP", "from above")],
    build=["Revolve the profile.", "Cut the flutes.", "White bar."],
    unknown=["exact side outline"],
)
for n, fid, l in (("mic_hi", "F5679", "HI"), ("mic_low", "F5717", "LOW")):
    P.put(
        "knob_mic_eq", f"mixer.{n}", TM[fid], "mixer", f"Mic EQ {l.lower()}", label=l, group_label="MIC EQ", manual_ref="mixer 21"
    )
P.move("mixer.sampler_vol", drw(327.5, "Z7", "middle of the drawn knob"), drw(169.34, "Z7", "middle of the drawn knob"))
key(
    "key_sampler",
    "Sampler SYNC and CUE key",
    TM["F51"],
    TM["F53"].w,
    TM["F53"].h,
    TM["F54"],
    RED,
    "lettering only",
    [("Z7", "plan"), ("ZTOP", "from above"), ("ZR_COLOR", "edge of both keys")],
    "rubber",
)
P.put(
    "key_sampler",
    "mixer.sampler_sync",
    TM["F51"],
    "mixer",
    "Sampler sync",
    cap_text="SYNC",
    sublabel="MASTER",
    manual_ref="mixer 18",
)
P.put(
    "key_sampler",
    "mixer.sampler_cue",
    TM["F55"],
    "mixer",
    "Sampler cue",
    cap_text="CUE",
    sublabel="TAP",
    manual_ref="mixer 19",
    light="#ff8a2a",
)
for a, b in (("osc_noise", "NOISE"), ("osc_drop", "SINE"), ("osc_laser", "SIREN"), ("osc_siren", "HORN")):
    P.change(f"mixer.{a}", name=f"Osc sampler: {b.lower()}", cap_text=b, group_label="OSC SAMPLER")
P.change("mixer.fx_echo", name="Sound color FX: space", cap_text="SPACE")
P.change("mixer.osc_assign", name="Osc sampler source", label="SOURCE", sublabel="USB A / INT. / USB B")

# ==== 5. PRINT
text = lambda t, b, c=WHT, src="Z6", **k: P.text(t, [f2(v) for v in b], src=src, color=c, **k)


def line(pts, w=0.3, c=WHT, src="Z6", **k):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_line",
        [f2(min(xs)), f2(min(ys)), f2(max(xs)), f2(max(ys))],
        src,
        points=[[f2(a), f2(b)] for a, b in pts],
        line_mm=w,
        color=c,
        **k,
    )


P.zone(
    [
        (48, 42, 70, 50),
        (203.5, 7, 234, 9.8),
        (203.5, 32.5, 234, 56),
        (17, 56, 40, 60),
        (17, 64, 70, 70.5),
        (17, 75, 70, 79.5),
        (247, 7, 290, 11),
        (242, 52, 296, 60),
        (242, 75, 296, 79.5),
        (250, 66.5, 288, 69),
        (269, 91, 297, 95),
        (272, 117, 297, 121),
        (269, 125.5, 299, 136),
        (281, 142, 287, 144),
        (17, 93, 40, 146),
        (46, 92, 60.5, 113.5),
        (69, 102, 84, 117),
        (34, 301, 53, 305),
        (30, 274, 57, 301),
        (22, 309, 64.5, 351),
        (22, 359, 64.5, 401),
        (84.5, 319.8, 125, 327.5),
        (122, 319.8, 152.5, 323.6),
        (197, 319.8, 228, 327.5),
        (231.5, 274, 261.5, 306),
        (231.5, 321.5, 246, 326),
        (236.5, 288, 257, 292),
        (248, 302, 296, 371),
        (131, 312, 144, 316),
        (258, 312, 286, 316),
        (35, 386, 51, 390),
    ],
    dx=(0, DX),
)
P.zone([(17, 40, 41, 45), (22, 30, 35, 35), (576, 15, 621, 27)])
for f in P.prints["top"]:
    if f.get("text") == "ON" and f.get("color") == RED:
        f["color"] = FXB
    if f.get("text") in ("1", "2") and f.get("color") == RED:
        f["color"] = "#5ab8ff"
    if f.get("text") == "CUE" and f.get("color") == INK:
        f["color"] = "#ffc38a"
    if f.get("text") in ("A", "B") and f.get("color") == INK and 20 < f["rect"][1] < 26:
        f["color"] = "#d9ee4a"
    if f.get("text") in ("NOISE", "DROP", "LASER", "SIREN") and f.get("color") == RED:
        f["color"] = YEL
        f["text"] = dict(DROP="SINE", LASER="SIREN", SIREN="HORN").get(f["text"], f["text"])
        f["rect"] = dict(
            NOISE=[527.33, 246.83, 538.28, 249.67],
            SINE=[547.87, 246.85, 556.16, 249.66],
            SIREN=[527.41, 265.53, 538.13, 268.37],
            HORN=[546.96, 265.52, 557.45, 268.36],
        )[f["text"]]
        f["src"] = "Z7"
    if f.get("text") == "ECHO":
        f["text"] = "SPACE"
        f["rect"] = [312.3, 246.8, 323.5, 249.7]
        f["src"] = "ZTOP"
    if f.get("text") == "OSCILLATOR":
        f["text"] = "OSC SAMPLER"
        f["rect"] = [527.6, 255.95, 557.4, 259.45]
        f["src"] = "Z7"
    if f.get("text") == "OSC ASSIGN":
        f["text"] = "SOURCE"
        f["rect"] = [534.64, 356.12, 550.36, 358.99]
        f["src"] = "Z7"
    if f.get("color") == "#c0302f" and f["rect"][0] > 520 and f["rect"][0] < 565 and f["rect"][1] > 230:
        f["color"] = WHT
    if f["kind"] == "printed_arc" and f.get("color") == "#c0302f":
        f["color"] = WHT
for s, dx in (("l", 0), ("r", DX)):
    m = lambda b: [b[0] + dx, b[1], b[2] + dx, b[3]]
    T = lambda t, b, c=WHT, **k: text(t, m(b), c, **k)

    def box(t, b, tb, c=TAGC):
        P.print(
            "printed_box",
            [f2(v) for v in m(b)],
            "Z6",
            color=c,
            corner_r=0.15,
            note="filled field, dark letters on it: second use of the key with SHIFT",
        )
        T(t, tb, INK)

    bar = lambda x, y, c=RED: P.print(
        "printed_line",
        [f2(x - 2.5 + dx), y - 0.5, f2(x + 2.5 + dx), y + 0.5],
        "Z6",
        points=[[f2(x - 2 + dx), y], [f2(x + 2 + dx), y]],
        line_mm=1.0,
        color=c,
        level=1.5,
        note="bar with round ends on the key",
    )
    L = lambda pts, *a, **k: line([[x + dx, y] for x, y in pts], *a, **k)
    L(
        [[48.28, 42.95], [67.11, 42.95], [69.87, 46.27], [67.11, 49.59], [48.28, 49.59], [48.28, 42.95]],
        0.35,
        note="white frame with a point to the right",
    )
    T("FX1" if dx == 0 else "FX2", (53.81, 44.47, 61.47, 47.94))
    if dx == 0:
        T("FX PANEL", (19.82, 21.53, 37.61, 24.27))
        box("SAMPLER PANEL", (17.41, 40.7, 39.23, 44.03), (18.36, 41.2, 38.27, 43.52))
        P.print("printed_frame", [17.4, 45.7, 39.23, 49.69], "Z6", line_mm=0.33, corner_r=0.56, color=WHT)
        T("WAKE UP", (21.42, 46.59, 35.32, 48.85))
        bar(28.29, 32.33)
    T("RELEASE FX", (208.69, 7.75, 229.6, 10.36))
    box("TIME", (204.71, 32.78, 216.19, 36.16), (208.6, 33.36, 215.56, 35.59))
    box("PUSH MODE", (216.82, 32.78, 233.46, 36.16), (220.3, 33.33, 232.76, 35.65))
    P.print("printed_icon", [f2(205.24 + dx), 33.4, f2(208.0 + dx), 35.5], "ZTOP", icon="small falling line: time", color=INK)
    P.print(
        "printed_arc",
        [f2(217.5 + dx), 33.4, f2(219.7 + dx), 35.6],
        "Z6",
        centre=[f2(218.6 + dx), 34.5],
        r_outer=1.1,
        arcs=[dict(a0=0, a1=360, w0=0.25, w1=0.25)],
        color=INK,
        note="small circle: push",
    )
    T("BEAT", (214.22, 37.53, 224.05, 40.29))
    box("AUTO", (204.71, 52.08, 216.35, 55.41), (206.31, 52.52, 214.76, 54.87))
    box("TAP", (221.36, 52.08, 233.01, 55.41), (224.35, 52.58, 230.13, 54.82))
    T("◄", (208.93, 44.97, 211.75, 47.23), FXB, level=1.5, note="on the key")
    T("►", (225.96, 44.97, 228.79, 47.23), FXB, level=1.5, note="on the key")
    P.print(
        "printed_box",
        [f2(v) for v in m((217.25, 42.33, 220.46, 49.83))],
        "Z6",
        color="#060606",
        corner_r=0.1,
        note="dark bridge between the two BEAT keys",
    )
    box("PUSH TAG TRACK", (255.89, 52.04, 281.53, 55.41), (260.0, 52.56, 280.95, 54.91))
    P.print(
        "printed_arc",
        [f2(256.57 + dx), 52.6, f2(258.8 + dx), 54.9],
        "Z6",
        centre=[f2(257.7 + dx), 53.75],
        r_outer=1.12,
        arcs=[dict(a0=0, a1=360, w0=0.25, w1=0.25)],
        color=INK,
        note="small circle: push",
    )
    T("SLIP REVERSE", (17.86, 56.23, 38.46, 59.06))
    T("SLIP", (54.38, 56.21, 62.4, 59.08))
    bar(28.29, 67.38)
    bar(58.32, 67.38)
    box("REVERSE", (17.19, 75.65, 39.56, 78.91), (21.56, 76.14, 35.29, 78.52))
    box("VINYL", (47.17, 75.66, 69.57, 78.92), (53.91, 76.22, 62.73, 78.46))
    T("·· INST. DOUBLES", (272.68, 56.7, 293.95, 59.05), "#c8c8c8")
    T("BACK", (248.43, 65.93, 258.95, 68.83), "#dcdcdc", level=1.5, note="on the key")
    T("LOAD", (278.76, 65.93, 288.82, 68.83), INK, level=1.5, note="dark letters on a lit blue field")
    box("AREA", (242.48, 75.76, 264.9, 79.09), (249.43, 76.31, 257.95, 78.54))
    box("RELATED TRACKS", (272.48, 75.76, 294.5, 79.09), (273.69, 76.26, 293.3, 78.58))
    T("VINYL SPEED ADJUST", (267.94, 87.45, 299.45, 90.29))
    T("TOUCH / BRAKE", (271.56, 91.88, 295.83, 94.23))
    L([[272.49, 117.06], [274.9, 117.06], [274.9, 120.06], [276.99, 120.06]], 0.3, note="step: stops at once")
    L([[290.99, 117.06], [292.8, 117.06], [295.4, 120.06], [296.99, 120.06]], 0.3, note="slope: stops slowly")
    T("MASTER", (276.0, 127.98, 291.39, 130.85))
    T("TEMPO", (277.0, 131.71, 290.31, 134.58))
    bar(283.71, 142.89)
    P.print(
        "printed_frame",
        [f2(v) for v in m((17.52, 96.62, 39.12, 145.49))],
        "Z6",
        line_mm=0.45,
        corner_r=1.0,
        color="#e6e6e6",
        title="GRID",
        title_gap=[f2(21.5 + dx), 96.5, f2(35.0 + dx), 96.8],
        note="thin white frame, open at the word GRID",
    )
    T("GRID", (23.25, 95.23, 33.33, 98.41))
    T("ADJUST", (21.4, 102.42, 35.62, 105.18))
    T("SLIDE", (22.98, 124.35, 33.72, 127.25))
    box("1/2X", (21.25, 117.07, 35.39, 120.4), (24.97, 117.58, 31.66, 119.92))
    box("2X", (21.25, 139.07, 35.39, 142.4), (26.44, 139.62, 30.19, 141.85))
    bar(28.29, 111.09)
    bar(28.29, 133.09)
    T(
        "− SEARCH +",
        (67.61, 100.62, 85.12, 117.95),
        "#3c3c3c",
        rotate_deg=-44.5,
        height_mm=2.9,
        note="in the grey field of the bent arrow",
    )
    c = (1, 3) if dx == 0 else (2, 4)
    T(f"({c[0]})+({c[1]}) DUAL", (18.43, 228.9, 38.44, 232.6), "#c8c8c8", note="both numbers stand in small rings")
    box("MASTER", (34.69, 300.49, 51.79, 303.82), (36.94, 300.98, 49.53, 303.33))
    T("SEQUENCER", (234.41, 275.68, 257.72, 278.74))
    T("OVERDUB", (231.1, 280.42, 246.0, 282.77), "#c0302f")
    T("START", (249.86, 280.42, 259.53, 282.77))
    P.print(
        "printed_frame", [f2(v) for v in m((232.51, 284.71, 244.51, 295.11))], "Z6", line_mm=0.5, corner_r=1.16, color="#c0302f"
    )
    P.print("printed_frame", [f2(v) for v in m((248.73, 284.71, 260.73, 295.11))], "Z6", line_mm=0.5, corner_r=1.16, color=WHT)
    L([[245.53, 289.91], [247.62, 289.91]], 0.3, GRY)
    T("●", (237.13, 288.41, 240.13, 291.41), RED, level=1.5, note="on the key")
    T("►", (253.13, 288.63, 256.33, 291.19), WHT, level=1.5, note="on the key")
    box("SAVE", (232.13, 297.12, 245.13, 300.44), (234.77, 297.63, 242.49, 299.98))
    box("SLOT", (247.91, 297.12, 260.92, 300.44), (250.66, 297.63, 258.58, 299.98))
    T("CAPTURE", (229.49, 302.6, 246.87, 305.7))
    P.print(
        "printed_box",
        [f2(v) for v in m((232.13, 322.1, 245.13, 328.37))],
        "Z6",
        color=TAGC,
        corner_r=0.1,
        note="filled field, dark letters on it: second use of the key with SHIFT",
    )
    T("SLICER", (234.33, 322.62, 242.68, 324.94), INK)
    T("CAPTURE", (233.06, 325.55, 243.96, 327.87), INK)
    L([[227.9, 313.86], [231.5, 313.86]], 0.3, GRY, note="thin line from SAMPLER to CAPTURE")
    for t_, b, tb in (
        ("BEAT JUMP", (84.79, 320.06, 114.69, 323.4), (91.14, 320.63, 108.74, 322.92)),
        ("PAD FX 2", (122.3, 320.06, 152.2, 323.4), (130.64, 320.63, 143.85, 322.86)),
        ("VELOCITY SAMPLER", (197.3, 320.06, 227.21, 323.4), (200.3, 320.57, 224.21, 322.89)),
        ("ACTIVE LOOP", (253.54, 320.07, 290.68, 323.4), (261.94, 320.58, 282.29, 322.9)),
    ):
        box(t_, b, tb)
    T("PAD FX 1", (129.48, 312.49, 145.01, 315.23), "#5aa6ff", level=1.5, note="on the key")
    T("AUTO BEAT LOOP", (255.73, 312.44, 288.7, 315.35), "#ffb36a", level=1.5, note="on the key")
    P.print(
        "printed_frame",
        [f2(v) for v in m((248.66, 303.86, 295.56, 370.61))],
        "Z6",
        line_mm=0.45,
        corner_r=1.0,
        color=WHT,
        title="LOOP",
        title_gap=[f2(262.8 + dx), 303.8, f2(281.2 + dx), 304.2],
        note="white frame, open at the word LOOP",
    )
    T("LOOP", (266.52, 302.52, 277.8, 305.72))
    T("BEAT", (267.61, 327.42, 277.1, 330.12))
    T("◄", (257.79, 327.71, 260.43, 329.82))
    T("►", (283.9, 327.71, 286.53, 329.82))
    for t_, b in (
        ("1/2X", (257.34, 335.5, 265.52, 338.44)),
        ("2X", (280.11, 335.57, 284.91, 338.38)),
        ("IN", (259.85, 353.57, 263.18, 356.38)),
        ("OUT", (278.52, 353.5, 286.4, 356.44)),
    ):
        T(t_, b, "#ffb36a", level=1.5, note="on the key")
    box("LOOP MOVE", (253.54, 342.8, 290.68, 346.13), (263.01, 343.31, 281.21, 345.66))
    T("◄", (257.83, 343.6, 259.97, 345.32), INK)
    T("►", (283.87, 343.6, 286.02, 345.32), INK)
    T("— 4 BEAT", (255.15, 347.18, 267.71, 349.16), GRY, note="long dash: hold the key")
    for b, w in (
        (
            (253.69, 361.06, 269.69, 367.33),
            (("RE-", (259.4, 361.63, 264.38, 363.86)), ("TRIGGER", (254.81, 364.51, 268.56, 366.83))),
        ),
        (
            (274.54, 361.06, 290.53, 367.33),
            (("RELOOP/", (275.95, 361.55, 289.53, 363.92)), ("EXIT", (279.37, 364.53, 285.89, 366.79))),
        ),
    ):
        P.print(
            "printed_box",
            [f2(v) for v in m(b)],
            "Z6",
            color=TAGC,
            corner_r=0.1,
            note="filled field, dark letters on it: second use of the key with SHIFT",
        )
        for t_, q in w:
            T(t_, q, INK)
# mixer, left column
P.zone(
    [
        (313, 109, 318.9, 112),
        (317, 109, 339, 167.3),
        (336, 62, 342, 94),
        (339, 123, 344, 155),
        (309, 207, 315.4, 210),
        (364.5, 262, 378, 270),
        (407, 262, 420, 270),
        (450, 262, 463, 270),
        (493, 262, 506, 270),
    ]
)
P.zone([(308, 168.2, 347, 173)])
TX = lambda t, b, c=WHT, src="Z7", **k: text(t, b, c, src, **k)
P.shift((316, 173.5, 339, 198), 0, -15.52)
line([[308.1, 44.2], [315.9, 44.2]], 0.35, src="ZTOP")
line([[339.1, 44.2], [346.9, 44.2]], 0.35, src="ZTOP")
TX("MIC LEVEL", (318.0, 42.75, 337.68, 45.62))
line([[308.1, 111.12], [319.5, 111.12]], 0.35, src="Z7")
line([[335.5, 111.12], [346.9, 111.12]], 0.35, src="Z7")
TX("MIC EQ", (321.09, 109.69, 334.25, 112.74))
TX("HI", (313.54, 122.56, 316.48, 125.05))
TX("LOW", (309.34, 139.6, 317.1, 142.1))
for y in (123.85, 140.85):
    P.print(
        "printed_dots",
        [319.2, f2(y - 8.35), 335.8, f2(y + 5)],
        "Z7",
        centre=[327.5, y],
        r_mm=7.84,
        dot_mm=0.9,
        angles_deg=[-120, -90, -60, -30, 30, 60, 90, 120],
        color=WHT,
        end_dashes=dict(angles_deg=[-150, 150], r0=7.4, r1=9.6, w=0.5),
    )
    line([[327.5, y - 8.55], [327.5, y - 6.7]], 0.5, src="Z7", note="middle mark of the scale")
    TX("−12", (317.2, f2(y + 7.0), 322.3, f2(y + 9.2)), src="ZTOP")
    TX("+12", (332.4, f2(y + 7.0), 337.6, f2(y + 9.2)), src="ZTOP")
P.print(
    "printed_dots",
    [308.11, 151.01, 346.91, 155.72],
    "Z7",
    dot_mm=0.3,
    pattern="halftone",
    row_step_mm=0.55,
    dot_step_mm=1.1,
    color=WHT,
    note="field of round dots: rows 0.55 mm apart, dots 1.1 mm apart in a row, every second row moved half a step; looks grey from afar",
)
TX("SAMPLER VOL", (313.1, 151.56, 342.3, 155.16))
for t, b, c in (("SYNC", (309.96, 194.19, 318.28, 196.54), "#e0392c"), ("CUE", (337.57, 194.18, 343.82, 196.53), "#ff8a2a")):
    TX(t, b, c, level=1.5, note="on the key")
for t, b, q in (
    ("MASTER", (308.54, 201.33, 319.83, 204.66), (309.26, 201.85, 319.14, 204.17)),
    ("TAP", (335.33, 201.31, 346.63, 204.64), (338.14, 201.89, 343.83, 204.12)),
):
    P.print("printed_box", list(b), "Z7", color=TAGC, corner_r=0.15, note="filled field, dark letters on it")
    TX(t, q, INK)
for c, b in (
    (3, (381.9, 77.0, 387.7, 84.9)),
    (1, (426.0, 77.0, 429.6, 84.9)),
    (2, (468.6, 77.0, 473.9, 84.9)),
    (4, (511.2, 77.0, 517.5, 84.9)),
):
    TX(str(c), b, src="ZTOP", note="channel number")
# meters: another scale than the sister unit
NUM = {"15": None, "12": "9", "9": "5", "6": "2", "0": "0", "-6": "-2", "-12": "-4", "-18": "-7", "-24": "-10", "-30": "-15"}
OFF = (0, 43.0, 85.99, 128.99)
mid = lambda f: (f["rect"][0] + f["rect"][2]) / 2
P.drop_prints(
    lambda f: f.get("text")
    and str(f["text"]).replace("− ", "-") in NUM
    and 86 < f["rect"][1] < 160
    and (540 < mid(f) < 544 or any(355 + o < mid(f) < 359.5 + o for o in OFF)),
    "top",
)
YS = {
    "9": (96.02, 98.04),
    "5": (103.75, 105.74),
    "2": (111.41, 113.40),
    "0": (119.11, 121.14),
    "-2": (126.81, 128.80),
    "-4": (134.55, 136.50),
    "-7": (142.25, 144.20),
    "-10": (149.91, 151.94),
    "-15": (157.65, 159.64),
}
WX = {
    "9": (356.33, 357.70),
    "5": (356.37, 357.72),
    "2": (356.36, 357.69),
    "0": (356.32, 357.68),
    "-2": (355.54, 358.57),
    "-4": (355.54, 358.60),
    "-7": (355.54, 358.66),
    "-10": (355.54, 359.55),
    "-15": (355.54, 359.49),
}
MX = {
    "9": (541.83, 543.19),
    "5": (541.87, 543.22),
    "2": (541.86, 543.19),
    "0": (541.83, 543.17),
    "-2": (539.64, 543.27),
    "-4": (539.64, 543.30),
    "-7": (539.64, 543.36),
    "-10": (539.27, 544.04),
    "-15": (539.27, 544.04),
}
for o in OFF:
    TX("OVER", (355.4 + o, 83.1, 363.0 + o, 85.3), "#c0302f", src="ZTOP")
    for t, (a, b) in WX.items():
        TX(t, (a + o, YS[t][0], b + o, YS[t][1]), src="ZTOP")
TX("OVER", (538.74, 88.25, 546.08, 90.34), "#c0302f", src="ZTOP")
for t, (a, b) in MX.items():
    TX(t.replace("-", "− "), (a, YS[t][0], b, YS[t][1]), src="ZTOP")
# right column
P.zone([(534, 378, 559, 381)])
TX("USB A", (526.81, 378.44, 536.03, 380.79))
TX("INT.", (540.21, 378.5, 545.58, 380.73))
TX("USB B", (549.13, 378.44, 558.33, 380.79))
for f in P.prints["top"]:
    if f["kind"] == "brand_mark" and f["rect"][0] > 300 and f["rect"][2] < 565:
        f["src"] = "ZTOP"
P.brand([575.2, 15.0, 624.0, 24.0], "ZTOP", "software partner logo: sign and word, white")
# front
P.drop_prints(lambda f: f["kind"] == "brand_mark", "front")
P.brand(
    [467.3, 47.3, 490.0, 51.9],
    "ZFRONT",
    "product name in white letters 4.6 mm high: write the neutral name of your model here",
    face="front",
)
P.brand([85.2, 37.6, 234.0, 64.0], "ZFRONT", "software partner logo, large: sign and word", face="front")
P.brand([625.5, 36.5, 799.5, 61.8], "ZFRONT", "maker logo, large", face="front")
# rear: picture px of two halves, each drawn 1900 px wide, turned into mm with the outer frames of the output and USB fields
P.drop_prints(
    lambda f: f.get("text") in ("MASTER 1", "MASTER 2", "BOOTH")
    or f.get("text") == "TRS"
    and f["rect"][0] < 300
    or f.get("note") == "between MIC 2 and TRS"
    or f["kind"] == "brand_mark",
    "rear",
)


def ra(x0, y0, x1, y1, half=0):
    X = lambda c: 870 - (c * 0.22732 + (435.6 if half else 3.73))
    Z = lambda c: 98.45 - ((c - (418.7 if half else 0)) * 0.22846 + 0.47)
    return [f2(X(x1)), f2(Z(y1)), f2(X(x0)), f2(Z(y0))]


RW = lambda t, b, c=WHT, h=0: P.text(t, ra(*b, h), src="ZREAR", face="rear", color=c)
RF = lambda b, h=0, note=None: P.print(
    "printed_frame", ra(*b, h), "ZREAR", face="rear", line_mm=0.4, corner_r=0.3, color=WHT, **({"note": note} if note else {})
)
P.brand(ra(90, 173, 285, 206), "ZREAR", "maker logo", face="rear")
for t, b in (
    ("MASTER OUT1", (747, 197, 864, 211)),
    ("MASTER OUT2", (980, 197, 1100, 211)),
    ("BOOTH OUT", (1160, 197, 1260, 211)),
):
    RW(t, b, INK)
P.print(
    "printed_line",
    [258.7, 39.0, 259.1, 49.5],
    "ZREAR",
    face="rear",
    points=[[258.9, 39.0], [258.9, 49.5]],
    line_mm=0.4,
    color="#b0b0b0",
    note="from the words MIC 2 down to the socket",
)
RF((307, 147, 522, 234), note="field for a serial number label, its sides open in the middle")
RF((307, 249, 522, 335), note="field for a serial number label, its sides open in the middle")
RF((642, 134, 1086, 176), note="three lines of small approval words: write none, or your own")
RF((1167, 136, 1297, 188))
RF((1301, 136, 1431, 188))
RW("CAUTION", (1197, 140, 1265, 155), INK)
RW("ATTENTION", (1322, 140, 1411, 155), INK)
for b, w in (
    ((1100, 136, 1163, 188), "white triangle with a dark lightning arrow"),
    ((1437, 136, 1498, 188), "white triangle with a dark exclamation mark"),
):
    P.print("printed_icon", ra(*b), "ZREAR", face="rear", icon=w, color=WHT)
RF((1434, 562, 1802, 641), 1, "rating plate: white frame, one upright line at a third, words inside")
RW("110-240 V~ 50/60 Hz 30 W", (1612, 569, 1783, 583), WHT, 1)
P.brand(ra(1445, 566, 1590, 640, 1), "ZREAR", "maker logo and lines with the product name", face="rear")
P.brand(ra(1611, 597, 1789, 611, 1), "ZREAR", "line that names the maker", face="rear")
P.print(
    "printed_icon", ra(1721, 659, 1744, 694, 1), "ZREAR", face="rear", icon="crossed-out waste bin over a bar", color="#d8d8d8"
)
P.brand(ra(1197, 732, 1385, 760, 1), "ZREAR", "two small lines that name the maker and the country of design", face="rear")

# ==== 6. CAMERAS, PROOF AND WORDS
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("ZTOP", "work/flat.json", "every control of the packet laid on the maker's straight picture of the DDJ-RZ")
for k, f in (("ZLEFT", "cam-left"), ("ZRIGHT", "cam-right"), ("ZFRONT", "cam-front")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "No picture of the bottom and none of the left end was found; the parts drawing shows five thin oblong feet, taken from the DDJ-SZ2. The right end is only seen at an angle.",
    "Heights of knobs, keys, caps and sockets come from the DDJ-SZ2 drawings: the DDJ-RZ manual only has drawings from above. The published height is the same (98.4 mm).",
    "The maker's drawing and straight picture show −∞ / +9 at VOLUME and LOW / HI at PARAMETER; real units and the maker's own photos show MIN / MAX at both, which is what the packet has.",
    "No picture of the inside was found.",
    "Small approval words on the rear wall are only given as frames.",
]
P.brief = dict(
    summary="Large four-channel club controller: three brushed black aluminium plates in a black case, two 202 mm jog wheels with a black rim with finger hollows, a dark spun plate, a blue light ring and a round display, sixteen lit pads, black fader caps and silver colour knobs.",
    start_from="The DDJ-SZ2 packet: the same case, plates, knobs, pads and sockets. Different: black jog rim, GRID keys, two BEAT keys, sequencer and capture keys, small MIC EQ knobs, sampler SYNC and CUE keys, black caps, other lights and words.",
    new_shapes=[
        "Small MIC EQ knob, 13 mm.",
        "Two BEAT keys that share one opening.",
        "Jog rim with 24 hollows that end in a crescent-shaped roof (as DDJ-SZ2).",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport.",
    "Jog: scratch on the plate, nudge on the rim; JOG FEELING sets how heavy it turns, VINYL SPEED ADJUST how fast the record stops.",
    "NEEDLE SEARCH: touch to jump in the track.",
    "GRID ADJUST and SLIDE with the jog: stretch or move the beat grid.",
    "HOT CUE, PAD FX 1, SLICER, SAMPLER choose what the eight pads do.",
    "SEQUENCER OVERDUB and START, CAPTURE: record and play sample patterns.",
    "AUTO BEAT LOOP, 1/2X, 2X, IN, OUT: loops. PARAMETER: options of the pad mode.",
    "MASTER TEMPO keeps the key when the tempo changes.",
    "DECK 1/3 and 2/4: which deck this side controls.",
    "FX 1 to 3 with ON, BEAT keys, RELEASE FX: effects of the software.",
    "Mixer per channel: input switch, FX 1/2, TRIM, HI, MID, LOW, COLOR, CUE, fader, crossfader assign.",
    "SOUND COLOR FX: SPACE, JET, PITCH, FILTER on the COLOR knobs. OSC SAMPLER: NOISE, SINE, SIREN, HORN.",
]
from quick import sockets

sockets(P, barrel=2.2)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
