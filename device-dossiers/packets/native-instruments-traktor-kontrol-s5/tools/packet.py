"""Native Instruments Traktor Kontrol S5 (2015) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

Scale: the manual states 50 x 32.2 x 6.6 cm. Its own straight-on artwork of the top (p.141) is 1.5543 wide to deep (500 : 321.7), so width and depth
are proved by the drawing itself; the scale comes from the width. x and y scale are equal (the ring of the TEMPO knob is round to 0.03 %).
Heights: h and every profile count from the face of the metal top plate, z from the desk."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-traktor-kontrol-s5"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
M, G, CE = (
    "traktor_kontrol_s5_manual_english.pdf",
    "traktor_kontrol_s5_setup_guide_english.pdf",
    "Controller_Editor_Manual_English_2017_11.pdf",
)
# ---- sources -------------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    M,
    page=141,
    title="Manual p.141: the maker's artwork of the whole top, straight on (unit 2,362 px wide)",
    tag="drw",
    tol=0.2,
)
P.source("DECK_D", M, page=143, title="Manual p.143: artwork of one deck", tag="drw", tol=0.2)
P.source("MIX_D", M, page=166, title="Manual p.166: artwork of the mixer with the channel letters", tag="drw", tol=0.2)
P.source("STRIP_D", M, page=157, title="Manual p.157: artwork of the touch strip with its row of lights", tag="drw", tol=0.3)
P.source(
    "REAR_D",
    M,
    page=180,
    title="Manual p.180: the maker's artwork of the rear, straight on (unit 1,417 px wide)",
    tag="drw",
    tol=0.25,
)
P.source(
    "FRONT_D",
    M,
    page=186,
    title="Manual p.186: the maker's artwork of the front, straight on (unit 1,417 px wide)",
    tag="drw",
    tol=0.25,
)
P.source(
    "GUIDE35",
    G,
    page=35,
    title="Setup guide p.35: line drawing of the rear with the side outline of the effect knobs",
    tag="drw",
    tol=1.0,
)
P.source("GUIDE36", G, page=36, title="Setup guide p.36: line drawing of the front, right end", tag="drw", tol=1.0)
P.source("CE196", CE, page=196, title="Controller Editor manual p.196: one deck with its controls named", tag="drw", tol=0.5)


def words(key, file, page, title):
    P.source(
        key, url=next(q["url"] for q in P.saved if q["file"].endswith(file)) + f"#page={page}", title=title, kind="page"
    )  # a page with words only is no picture


words("SPEC", M, 210, "Manual p.210: dimensions and weight")
words("SPEC_IO", M, 207, "Manual p.207 to 209: sockets, audio and power")
P.source(
    "VTOP",
    "virtualdj_Layout.png",
    title="Maker render of rear, top and front, straight on, with number labels (VirtualDJ hardware guide, 1,200 px)",
    tag="photo",
    tol=0.4,
)
P.source("VDECK", "virtualdj_Deck.png", title="The same render, one deck enlarged (647 px)", tag="photo", tol=0.25)
P.source("VMIX", "virtualdj_Mixer.png", title="The same render, mixer enlarged (600 px)", tag="photo", tol=0.3)
P.source("VFX", "virtualdj_Effects.png", title="The same render, effect knobs and keys enlarged (549 px)", tag="photo", tol=0.3)
P.source("VREAR", "virtualdj_Rear_panel.png", title="The same render, rear enlarged (800 px)", tag="photo", tol=0.4)
P.source("VFRONT", "virtualdj_Front_panel.png", title="The same render, front right end enlarged (350 px)", tag="photo", tol=0.5)
T, R, F = (
    P.drawing("work/top-art2.json", "TOP"),
    P.drawing("work/rear-art.json", "REAR_D"),
    P.drawing("work/front-art.json", "FRONT_D"),
)
art = lambda v, how, tol=0.2, src="TOP": drw(v, src, how, tol)
rear = lambda v, how, tol=0.25: drw(v, "REAR_D", how, tol)

# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(500, "SPEC", "50 cm"), art(321.7, "case outline, 1,519.98 px at 4.72494 px per mm; the maker states 32.2 cm", 0.4)
CASE = rear(42.0, "case without feet: 41.98 on the rear artwork, 42.10 on the front artwork", 0.2)
FOOT = rear(3.3, "case to desk: 3.58 on the rear artwork, 2.82 on the front artwork", 0.4)
H = FOOT + CASE
DX = 350.0  # right deck = left deck moved by this
XC = dict(C=172.28, A=211.25, B=288.56, D=327.50)  # channel columns, rear artwork order C A B D
# heights above the top plate --------------------------------------------------------------------------------------------------
PERSP = "the knob tops lie further apart than their printed rings on the straight-on render, because its camera stands about 1.08 m above the plate; "
hz = lambda v, how, tol=0.5, src="VMIX": photo(v, src, PERSP + how, tol)
KNOB_H, GAIN_H, FILT_H = (
    hz(20.7, "pointer tops 1.0193 to 1.0196 times as far apart; this knob is the tallest piece, so it makes up the stated 66 mm"),
    hz(17.0, "1.0160 times"),
    hz(15.3, "1.0144 times"),
)
ENC_H, CAP_H = hz(16.2, "about 1.015 times", 1.0, "VDECK"), hz(9.0, "about 1.0084 times", 0.8)
KEY_H, SQ_H, PAD_H, TR_H = (
    hz(0.6, "effect keys 1.00056 times", 0.3, "VTOP"),
    hz(1.1, "1.00105 times", 0.4, "VTOP"),
    hz(0.8, "pads 1.00076 times", 0.3, "VTOP"),
    hz(0.85, "transport keys 1.00078 times", 0.3, "VTOP"),
)

P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol S5",
    maker="Native Instruments GmbH",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2015, "SPEC", "the manual names software version 1.4 (12/2015)"),
    status="discontinued",
    naming='Show as "in the style of a four-channel DJ controller without jog wheels"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=art(0.6, "corners look sharp on the artwork", 0.5),
    published=dict(
        width_mm=pub(500, "SPEC"),
        depth_mm=pub(322, "SPEC"),
        height_mm=pub(66, "SPEC", "desk to the top of the tallest knob"),
        weight_kg=pub(3.7, "SPEC"),
    ),
    measured=dict(case_height_without_feet_mm=CASE, body_bottom_above_desk_mm=FOOT),
    feet=dict(count=5, note="three bars across the rear, two across the front"),
    engine=dict(
        body_color="#161617",
        face_color="#161617",
        top_color="#1d1d1e",
        legend_color="#e4e4e4",
        legend_dim_color="#e4892a",
        top_roughness=0.42,
        top_metalness=0.6,
    ),
)
P.materials = [
    dict(
        part="top plate",
        material="brushed aluminium, black (est)",
        finish="hairlines run left to right",
        color="#1d1d1e",
        src="VTOP",
    ),
    dict(part="case", material="plastic (est)", finish="fine matt", color="#161617", src="VREAR"),
]
P.specs = dict(
    power=pub(15, "SPEC_IO", "power supply 15 V DC, 2660 mA"),
    audio="48 kHz, 24 bit",
    weight_kg=pub(3.7, "SPEC"),
    software="Traktor",
)
P.io = [
    dict(panel="rear", what="MAIN OUT, RCA pair", count=1),
    dict(panel="rear", what="MAIN OUT, XLR male, balanced", count=2),
    dict(panel="rear", what="BOOTH OUT, 6.35 mm TRS", count=2),
    dict(panel="rear", what="AUX MIC, 6.35 mm TRS", count=1),
    dict(panel="rear", what="AUX LINE, RCA pair", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="rear", what="USB 2.0 type B", count=1),
    dict(panel="rear", what="DC 15 V 2.66 A", count=1),
    dict(panel="rear", what="power button", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
    dict(panel="front", what="PHONES 6.35 mm", count=1),
]
P.check("depth of the case on the top artwork, scaled by the width", 321.69, 322, "SPEC", 0.5)
P.check(
    "picture area of the display (4.3 inch panel, standard-parts lcd_4_3: 95.04 mm) on the top artwork", 95.37, 95.04, "TOP", 0.8
)
P.check("hole of the 6.35 mm jacks on the rear artwork", 6.35, 6.35, "REAR_D", 3)
P.check("barrel of the RCA sockets on the rear artwork (standard-parts: 8.3 mm)", 8.43, 8.3, "REAR_D", 3)

# ---- case pieces -----------------------------------------------------------------------------------------------------------
BAR = art(14.0, "seam line behind the effect knobs", 0.3)
LOW = art(307.6, "seam line in front of the transport keys", 0.3)
P.part(
    "bottom_case",
    "Case with its front and rear bar",
    "chassis",
    dict(w=W, d=D, h=CASE),
    look=dict(type="chassis"),
    dims=dict(
        pocket_w=est(500.0, "the plate runs to both ends on the artwork", 1),
        pocket_d=LOW - BAR,
        pocket_depth=est(1.5, "usual thickness of a metal top plate", 0.7),
        rear_bar_d=BAR,
        front_bar_d=D - LOW,
    ),
    profile=dict(
        kind="outline_xz",
        what="front view of the case, x from the left edge, z above the desk",
        pts=[
            [6, float(FOOT)],
            [0, 11],
            [0, float(H) - 0.6],
            [0.6, float(H)],
            [499.4, float(H)],
            [500, float(H) - 0.6],
            [500, 11],
            [494, float(FOOT)],
        ],
        c="drw",
        src="REAR_D",
        tol=1.0,
    ),
    material="plastic (est)",
    colour="#161617",
    finish="fine matt",
    detail=["The rear 14 mm and the front 14 mm of the top belong to the case; the metal plate lies between them."],
    refs=[("REAR_D", "rear outline"), ("FRONT_D", "front outline"), ("VREAR", "rear wall")],
    build=["Extrude the outline along the depth.", "Cut the pocket for the top plate."],
    unknown=["wall thickness", "screws of the underside"],
)
P.part(
    "top_plate",
    "Top plate (cover)",
    "plate",
    dict(w=W, d=LOW - BAR, h=est(1.5, "usual thickness of a metal top plate", 0.7)),
    look=dict(type="plate"),
    dims=dict(
        deck_seam_x_left=art(150.2, "middle of the grey line", 0.3), deck_seam_x_right=art(350.3, "middle of the grey line", 0.3)
    ),
    material="brushed aluminium, black (est)",
    colour="#1d1d1e",
    finish="hairlines from left to right",
    detail=["Two seams split it into deck, mixer, deck."],
    refs=[("TOP", "outline and every opening"), ("VTOP", "brushed look"), ("VMIX", "middle panel")],
    build=["Flat plate between the two bars of the case.", "Cut one opening for every control from assembly.json."],
    unknown=["thickness"],
)
P.part(
    "foot",
    "Rubber foot bar",
    "foot",
    dict(w=rear(54.1, "three bars of the same width", 0.3), d=est(12, "the depth of the bars shows only from below", 6), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[("REAR_D", "three bars across the rear"), ("FRONT_D", "two bars across the front")],
    build=["Flat bar."],
    unknown=["depth"],
)
P.part(
    "display_glass",
    "Display glass",
    "panel",
    dict(
        w=art(149.5, "left edge to the deck seam", 0.5),
        d=art(79.0, "between the two lines, y 60.2 to 139.2", 0.4),
        h=est(1.0, "looks slightly raised on the render", 0.8),
    ),
    look=dict(type="panel"),
    material="glossy black plastic or glass",
    colour="#050506",
    finish="high gloss",
    refs=[("TOP", "plan"), ("VDECK", "gloss")],
    build=["Flat slab, printed black behind the border."],
    unknown=["thickness"],
)


# ---- controls --------------------------------------------------------------------------------------------------------------
def knob(id, name, dia, h, top, ptr, ring, refs, detail, kind="knob", skirt=1.8, **k):
    r, t, hh = float(dia) / 2, float(top) / 2, float(h)
    P.part(
        id,
        name,
        kind,
        dict(dia=dia, h=h, top_dia=top),
        look=dict(type=kind, style="pointer" if ptr else "encoder_small", cap_color="#1c1c1d", body_color="#141415"),
        dims=dict(opening_dia=ring, **(dict(pointer_w=ptr[0], pointer_len=ptr[1]) if ptr else {})),
        profile=dict(
            kind="revolve",
            rz=[[r, 0], [r, skirt], [r - 0.8, skirt + 1.2], [t + 0.9, hh - 1.0], [t, hh], [0, hh]],
            base="face of the top plate",
            c="est",
            src="GUIDE35",
            tol=1.0,
        ),
        material="plastic",
        colour="#161617",
        finish="satin black",
        detail=detail,
        motion=dict(kind="rotate", axis="z", range_deg=None if not ptr else est(300, "ring print is open at the bottom", 10)),
        refs=refs,
        build=["Revolve the profile.", "Cut the flutes."] + (["Add the white pointer."] if ptr else []),
        unknown=["shaft bore"],
        **k,
    )


knob(
    "knob_small",
    "Small rotary knob (effects, HI, MID, LOW, MAIN, BOOTH, CUE MIX, CUE VOL)",
    photo(15.2, "VFX", "base of the knob; the artwork draws 14.67", 0.4),
    KNOB_H,
    photo(10.6, "VFX", "flat top", 0.6),
    (art(1.2, "white line"), art(5.8, "white line")),
    est(9.0, "hole for the shaft, hidden under the knob", 2),
    [("TOP", "plan with pointer"), ("GUIDE35", "side outline"), ("VFX", "four effect knobs enlarged")],
    ["White pointer line over the top and down the side."],
)
knob(
    "knob_gain",
    "GAIN knob",
    photo(12.2, "VMIX", "base of the knob; the artwork draws 11.66", 0.4),
    GAIN_H,
    photo(8.0, "VMIX", "flat top", 0.6),
    (art(0.9, "white line"), art(4.7, "white line")),
    est(8.0, "hole for the shaft, hidden under the knob", 2),
    [("TOP", "plan"), ("VMIX", "four knobs")],
    ["A smaller sister of knob_small."],
)
knob(
    "knob_filter",
    "FILTER knob",
    photo(19.0, "VMIX", "base of the knob; the artwork draws 18.79", 0.4),
    FILT_H,
    photo(14.2, "VMIX", "flat top", 0.8),
    (art(1.2, "white line"), art(8.1, "white line")),
    est(9.0, "hole for the shaft, hidden under the knob", 2),
    [("TOP", "plan"), ("VMIX", "four knobs")],
    ["Large and flat."],
)
knob(
    "encoder_browse",
    "Push encoder knob (BROWSE, LOOP, TEMPO)",
    photo(19.0, "VDECK", "base of the knob; the artwork draws 18.78", 0.4),
    ENC_H,
    photo(12.6, "VDECK", "flat top", 0.8),
    None,
    est(9.0, "hole for the shaft, hidden under the knob", 2),
    [("TOP", "plan"), ("VDECK", "BROWSE and LOOP knob"), ("VMIX", "TEMPO knob")],
    ["No pointer; the top is dished in the middle."],
    kind="encoder",
)

GAPK = photo(0.35, "VDECK", "dark line round the key", 0.2)


def key(id, name, s, h, colour, light, refs, style="rect", gap=GAPK, r=0.8, kind="button", type="button", travel=0.4, **k):
    P.part(
        id,
        name,
        kind,
        dict(w=s.w, d=s.h, h=h, corner_r=est(r, "corners drawn with a small round", 0.3)),
        look=dict(type=type, style=style, light=light, hole=dict(w=plain(s.w + 2 * gap), d=plain(s.h + 2 * gap))),
        dims=dict(
            opening_w=s.w + 2 * gap,
            opening_d=s.h + 2 * gap,
            opening_corner_r=est(r + 0.3, "follows the key", 0.3),
            top_bevel=est(0.25, "fine light edge", 0.2),
            **k.pop("dims", {}),
        ),
        material=k.pop("material", "translucent plastic (est)"),
        colour=colour,
        finish=k.pop("finish", "satin"),
        light=dict(colour=light, where=k.pop("where", "the whole key glows")),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "tact switch under the key", 0.3)),
        refs=refs,
        build=k.pop("build", ["Rounded box with a small top bevel.", "Cut the opening in the cover."]),
        **k,
    )


key(
    "key_transport",
    "SYNC, CUE and PLAY key",
    T["Ltr2"],
    TR_H,
    "#8f8f90",
    "#22d653",
    [("TOP", "plan"), ("VDECK", "lit keys"), ("DECK_D", "keys with light off")],
)
key(
    "key_shift",
    "SHIFT key",
    T["Ltr1"],
    TR_H,
    "#b9b9ba",
    "#ffffff",
    [("TOP", "plan"), ("VDECK", "light grey key with a dark field")],
    dims=dict(field_w=T["Lshiftin"].w, field_d=T["Lshiftin"].h),
)
key("key_fx", "Effect key", T["Lfxkey1"], KEY_H, "#8f8f90", "#f59a1c", [("TOP", "plan"), ("VFX", "lit keys")])
key("key_cue", "Mixer CUE key", T["cueA"], KEY_H, "#8f8f90", "#2a8cff", [("TOP", "plan"), ("VMIX", "lit keys")])
key(
    "key_mode",
    "Framed key (DECK, HOTCUE, FREEZE, REMIX, FLUX, AUX)",
    T["Lmode1"],
    KEY_H,
    "#121213",
    "#2a8cff",
    [("TOP", "plan"), ("VDECK", "frames lit in four colours")],
    style="framed",
    where="frame round the edge and the lettering",
    dims=dict(
        inner_w=T["Lmodein1"].w if "Lmodein1" in T.F else art(21.59, "inner edge of the frame"),
        inner_d=T["Lmodein1"].h if "Lmodein1" in T.F else art(6.56, "inner edge of the frame"),
    ),
)
key(
    "key_square",
    "Small square key (effect assign, S, Q, FILTER on)",
    T["fxlA"],
    SQ_H,
    "#8f8f90",
    "#f59a1c",
    [("TOP", "plan"), ("VMIX", "lit keys")],
)
key(
    "key_back",
    "BACK key",
    T["Lback1"] if "Lback1" in T.F else T["Lback"],
    SQ_H,
    "#121213",
    "#2a8cff",
    [("TOP", "plan"), ("VDECK", "dark key with an arrow")],
    style="framed",
)
key(
    "key_display",
    "Key beside the display",
    T["Ldl1"],
    est(1.2, "stands out of the display glass a little", 0.6),
    "#0c0c0d",
    "#ffffff",
    [("TOP", "plan"), ("DECK_D", "four keys on each side")],
)
key(
    "pad",
    "Pad",
    T["Lpad1"],
    PAD_H,
    "#8f8f90",
    "#2a8cff",
    [("TOP", "plan"), ("VDECK", "eight lit pads")],
    kind="pad",
    type="performance_pad",
    r=1.0,
    travel=0.6,
    material="translucent rubber (est)",
)
P.part(
    "display",
    "Display, 4.3 inch",
    "display",
    dict(w=T["Llcd"].w, d=T["Llcd"].h, h=est(0.05, "lies under the glass", 0.05)),
    look=dict(type="display", style="lcd"),
    material="LCD",
    colour="#0a0a0c",
    finish="gloss",
    light=dict(where="picture area", note="show our own generic picture, never the maker's screen"),
    refs=[("TOP", "picture area"), ("VDECK", "picture area"), ("CE196", "deck")],
    build=["Emissive picture on the glass slab."],
    standard="lcd-4.3-480x272",
)
P.part(
    "strip_window",
    "Touch strip window with 25 lights",
    "lens",
    dict(w=T["Lglass"].w, d=T["Lglass"].h, h=est(0.2, "nearly flush with the plate", 0.3)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=T["Lglass"].w,
        opening_d=T["Lglass"].h,
        leds_below_window_top=est(0.1, "close under the face", 0.1),
        led_w=photo(2.3, "VDECK", "lit field", 0.15),
        led_d=photo(1.4, "VDECK", "lit field", 0.15),
        led_pitch=photo(4.779, "VDECK", "25 lights, first to last 114.69 mm", 0.03),
        led_count=photo(25, "VDECK", "counted", 0),
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="gloss",
    light=dict(colour="#1d6f9a blue, #ffc24a and #d0743c for the play position", count=25),
    refs=[("TOP", "window"), ("STRIP_D", "window and lights"), ("VDECK", "lit row")],
    build=["Flat window.", "25 lit fields behind it."],
)
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(w=T["Lstrip"].w, d=T["Lstrip"].h, h=est(0.7, "a raised bar with bevelled ends on the render", 0.4)),
    look=dict(type="touch_strip"),
    material="plastic",
    colour="#2a2a2b",
    finish="fine grain",
    refs=[("TOP", "plan"), ("VDECK", "grain and bevel"), ("STRIP_D", "enlarged")],
    build=["Flat bar with bevelled edges."],
)
P.part(
    "loop_window",
    "Loop length window",
    "lens",
    dict(
        w=photo(17.3, "VDECK", "x 98.7 to the ring", 0.5),
        d=photo(8.3, "VDECK", "y 150.1 to 158.4", 0.3),
        h=est(0.1, "flush", 0.2),
    ),
    look=dict(type="label"),
    dims=dict(opening_w=est(17.3, "as the window", 0.5), opening_d=est(8.3, "as the window", 0.3)),
    material="black gloss plastic",
    colour="#060607",
    finish="gloss",
    light=dict(colour="#1ea6d8", where="figure for the loop length"),
    refs=[("TOP", "plan"), ("VDECK", "lit dash")],
    build=["Flat window left of the LOOP knob."],
)
P.part(
    "meter_lens",
    "Channel level window",
    "lens",
    dict(w=T["meterC"].w, d=T["meterC"].h, h=est(0.1, "flush", 0.2)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=T["meterC"].w,
        opening_d=T["meterC"].h,
        leds_below_window_top=est(0.05, "close under the face", 0.1),
        led_w=art(1.3, "light", 0.15, "MIX_D"),
        led_d=art(4.75, "light", 0.15, "MIX_D"),
        led_pitch=art(6.49, "11 lights", 0.03, "MIX_D"),
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="gloss",
    light=dict(colour="#2aa6e0 from below, #f08c28 on top", count=11),
    refs=[("TOP", "window"), ("MIX_D", "11 lights"), ("VMIX", "lit")],
    build=["Flat window.", "11 lit fields."],
)
P.part(
    "meter_main",
    "Main level window",
    "lens",
    dict(w=T["mmL"].w, d=T["mmL"].h, h=est(0.1, "flush", 0.2)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        opening_w=T["mmL"].w,
        opening_d=T["mmL"].h,
        leds_below_window_top=est(0.05, "close under the face", 0.1),
        led_w=art(1.3, "light", 0.2, "MIX_D"),
        led_d=art(1.5, "light", 0.2, "MIX_D"),
        led_pitch=photo(3.64, "VMIX", "five lights; the artwork has 3.44", 0.2),
    ),
    material="black gloss plastic",
    colour="#060607",
    finish="gloss",
    light=dict(colour="#2aa6e0 from below, #f08c28 on top", count=5),
    refs=[("TOP", "window"), ("MIX_D", "five lights"), ("VMIX", "lit")],
    build=["Flat window.", "Five lit fields."],
)
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(cap=dict(w=T["capC"].w, d=T["capC"].h, h=CAP_H, color="#1a1a1b", line=True, line_color="#f0f0f0")),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white line",
    motion=dict(kind="slide", travel_mm=art(45.3, "scale, 15 marks", 0.3)),
    refs=[("TOP", "plan"), ("VMIX", "four caps")],
    build=["Cap with a white line across."],
    unknown=["stem under the cap"],
)
P.part(
    "cross_cap",
    "Crossfader cap",
    "fader_cap",
    dict(cap=dict(w=T["capX"].h, d=T["capX"].w, h=CAP_H, color="#1a1a1b", line=True, line_color="#f0f0f0")),
    look=dict(type="crossfader"),
    material="plastic",
    colour="#1a1a1b",
    finish="satin black, white line",
    motion=dict(kind="slide", travel_mm=art(42.3, "scale, 17 marks", 0.3)),
    refs=[("TOP", "plan"), ("VMIX", "cap")],
    build=["As the channel cap, turned a quarter."],
    same_as="fader_cap",
)

# ---- sockets ---------------------------------------------------------------------------------------------------------------
for id, name, c in (("rca_red", "RCA socket, red (right)", "#c8202a"), ("rca_white", "RCA socket, white (left)", "#e9e9e6")):
    P.part(
        id,
        name,
        "socket",
        dict(dia=R["main_r_barrel"].w, protrude=est(7.5, "length of the barrel of a usual panel socket (standard-parts)", 2)),
        look=dict(type="socket", style=id),
        dims=dict(
            recess_dia=R["main_r_ring"].w,
            insert_dia=R["main_r_ins"].w,
            pin_hole_dia=R["main_r_pin"].w,
            pitch=rear(16.98, "centre to centre"),
        ),
        material="nickel barrel, plastic insert",
        colour=c,
        finish="nickel",
        refs=[("REAR_D", "four circles"), ("VREAR", "rear")],
        build=["Dished recess, metal barrel, coloured insert."],
        standard="rca-panel-jack",
        same_as=None if id == "rca_red" else "rca_red",
    )
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(dia=R["xlr_r_in"].w, protrude=est(0.5, "collar nearly flush", 0.5)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(recess_dia=R["xlr_r_outer"].w, pin_dia=R["xr1"].w),
    material="plastic",
    colour="#0b0b0c",
    finish="satin",
    refs=[("REAR_D", "three pins"), ("VREAR", "both sockets")],
    build=["Round well with three pins."],
    standard="xlr-male-panel",
)
P.part(
    "jack_trs",
    "6.35 mm jack socket",
    "socket",
    dict(dia=R["booth_r_outer"].w, protrude=est(0.6, "low collar", 0.5)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=R["booth_r_in"].w, hole_dia=rear(6.35, "dark hole")),
    material="metal ring",
    colour="#8d8d90",
    finish="satin metal",
    refs=[("REAR_D", "three circles"), ("VREAR", "three sockets"), ("FRONT_D", "phones")],
    build=["Ring with a dark hole."],
    standard="jack-6.35-panel",
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=R["usb_plate"].w, hgt=R["usb_plate"].h, recess=est(1.0, "just inside the wall", 0.8)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(hole_w=R["usb_hole"].w, hole_h=R["usb_hole"].h),
    material="steel shell, orange insert",
    colour="#e88a1c",
    finish="plated",
    refs=[("REAR_D", "plate, shell, tongue"), ("VREAR", "orange insert")],
    build=["Use the shared USB-B socket with an orange tongue."],
    standard="usb-b-receptacle",
)
P.part(
    "dc_jack",
    "Power socket",
    "socket",
    dict(w=R["dc_plate"].w, hgt=R["dc_plate"].h, recess=est(1.0, "just inside the wall", 0.8)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        bore_dia=R["dc_bore"].w, pin_dia=R["dc_pin"].w, bore_above_middle=rear(1.23, "bore sits above the middle of the block")
    ),
    material="black plastic",
    colour="#0c0c0d",
    finish="satin",
    refs=[("REAR_D", "block, bore and pin"), ("VREAR", "rear")],
    build=["Black block with a round bore and a pin."],
    standard="dc-barrel-jack",
)
P.part(
    "power_button",
    "Power button",
    "switch",
    dict(dia=R["power_outer"].w, protrude=est(2.5, "stands out of the wall on the render", 1.5)),
    look=dict(type="switch", style="push_round"),
    material="plastic",
    colour="#1b1b1c",
    finish="satin black",
    motion=dict(kind="press", axis="y", travel_mm=est(3, "latching push switch", 1.5)),
    refs=[("REAR_D", "round button"), ("VREAR", "round button")],
    build=["Round button."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=rear(6.7, "inner edge", 0.3), hgt=rear(2.95, "inner edge", 0.3), recess=est(4, "usual depth of the slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(frame_w=R["lock"].w, frame_h=R["lock"].h),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    refs=[("REAR_D", "slot"), ("VREAR", "slot under the lock sign")],
    build=["Rounded slot."],
    standard="kensington-slot",
)
P.part(
    "jack_mini",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=F["mini_outer"].w, protrude=est(0.4, "low collar", 0.4)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=F["mini_in"].w),
    material="metal ring",
    colour="#a9a9ab",
    finish="metal",
    refs=[("FRONT_D", "two circles"), ("VFRONT", "light ring")],
    build=["Ring with a dark hole."],
    standard="jack-3.5-panel",
)

# ---- places ----------------------------------------------------------------------------------------------------------------
P.place("bottom_case", "case", float(W) / 2, float(D) / 2, est(0, "the outline counts from the desk", 0))
P.place("top_plate", "plate", float(W) / 2, (BAR + LOW) / 2, H - 1.5, parent="case")
for i, (x, y) in enumerate(((41.1, 12), (250.0, 12), (458.8, 12))):
    P.place(
        "foot",
        f"foot_rear_{i + 1}",
        500 - rear(x, "middle of the bar, counted from the viewer's left", 0.4),
        est(y, "the bars sit near the edge; their depth place was not seen", 8),
        0,
        parent="case",
    )
for i, x in enumerate((41.95, 458.65)):
    P.place(
        "foot",
        f"foot_front_{i + 1}",
        drw(x, "FRONT_D", "middle of the bar", 0.4),
        est(309, "the bars sit near the edge; their depth place was not seen", 8),
        0,
        parent="case",
    )
STRIPX = [17.94 + 4.779 * i for i in range(25)]
for s, n, dx in (("deck_left", "L", 0.0), ("deck_right", "R", DX)):
    t = lambda k: T[n + k]
    P.place(
        "display_glass",
        f"{s}.glass",
        art(74.75 if n == "L" else 425.25, "middle between the case edge and the seam", 0.4),
        art(99.7, "middle of the two lines", 0.3),
        H,
        parent="plate",
    )
    P.put("display", f"{s}.display", t("lcd"), s, "Display", z_base=H + 1.0)
    for i in range(4):
        P.put("knob_small", f"{s}.fx_knob_{i + 1}", t(f"fxring{i + 1}"), s, f"Effect knob {i + 1}")
        P.put("key_fx", f"{s}.fx_key_{i + 1}", t(f"fxkey{i + 1}"), s, f"Effect key {i + 1}")
        P.put("key_display", f"{s}.display_left_{i + 1}", t(f"dl{i + 1}"), s, f"Display key left {i + 1}", z_base=H + 1.0)
        P.put("key_display", f"{s}.display_right_{i + 1}", t(f"dr{i + 1}"), s, f"Display key right {i + 1}", z_base=H + 1.0)
        P.put(
            "key_mode",
            f"{s}.mode_{i + 1}",
            t(f"mode{i + 1}"),
            s,
            ("HOTCUE", "FREEZE", "REMIX", "FLUX")[i],
            cap_text=("HOTCUE", "FREEZE", "REMIX", "FLUX")[i],
        )
        P.put(
            "key_shift" if i == 0 else "key_transport",
            f'{s}.{("shift", "sync", "cue", "play")[i]}',
            t(f"tr{i + 1}"),
            s,
            ("SHIFT", "SYNC", "CUE", "PLAY")[i],
            cap_text=("SHIFT", "SYNC", "CUE", "PLAY")[i],
            light=("#ffffff", "#22d653", "#2a8cff", "#22d653")[i],
        )
    for i in range(8):
        P.put("pad", f"{s}.pad_{i + 1}", t(f"pad{i + 1}"), s, f"Pad {i + 1}")
    P.put(
        "encoder_browse", f"{s}.browse", t("browsering") if n + "browsering" in T.F else t("browse"), s, "BROWSE", label="BROWSE"
    )
    P.put("encoder_browse", f"{s}.loop", t("loopring") if n + "loopring" in T.F else t("loop"), s, "LOOP", label="LOOP")
    P.put("key_back", f"{s}.back", t("back"), s, "BACK")
    P.put(
        "key_mode",
        f"{s}.deck",
        (art(74.9 + dx, "middle of the key", 0.3), art(154.25, "middle of the key", 0.3)),
        s,
        "DECK",
        cap_text="DECK",
    )
    P.put(
        "strip_window",
        f"{s}.strip_window",
        t("glass"),
        s,
        "Touch strip window",
        leds=dict(count=1, pitch=1, y0=255.07, columns=[round(x + dx, 2) for x in STRIPX], w=2.3, d=1.4, colors=["#1d6f9a"]),
    )
    P.put("touch_strip", f"{s}.strip", t("strip"), s, "Touch strip", z_base=H + 0.2)
    P.put(
        "loop_window",
        f"{s}.loop_window",
        (photo(107.4 + dx, "VDECK", "middle of the visible part", 0.5), photo(154.25, "VDECK", "middle", 0.3)),
        s,
        "Loop length",
    )
for c in "CABD":
    x = art(XC[c], f"column of channel {c}", 0.1)
    s = "mixer"
    P.put("knob_gain", f"mixer.gain_{c.lower()}", T[f"gainring{c}"], s, f"GAIN, channel {c}", label="GAIN")
    for k, y in (("hi", 66.7), ("mid", 96.76), ("low", 126.64)):
        P.put("knob_small", f"mixer.{k}_{c.lower()}", T[f"{k}ring{c}"], s, f"{k.upper()}, channel {c}", label=k.upper())
    P.put("knob_filter", f"mixer.filter_{c.lower()}", T[f"filterring{c}"], s, f"FILTER, channel {c}", label="FILTER")
    P.put("key_square", f"mixer.fx_left_{c.lower()}", T[f"fxl{c}"], s, f"Effect unit 1 to channel {c}", cap_text="◄")
    P.put("key_square", f"mixer.fx_right_{c.lower()}", T[f"fxr{c}"], s, f"Effect unit 2 to channel {c}", cap_text="►")
    P.put("key_square", f"mixer.filter_on_{c.lower()}", T[f"fon{c}"], s, f"Filter on, channel {c}")
    P.put("key_cue", f"mixer.cue_{c.lower()}", T[f"cue{c}"], s, f"CUE, channel {c}", cap_text="CUE")
    sx = dict(C=172.3, A=211.2, B=288.5, D=327.45)[c]
    P.put(
        "fader_cap",
        f"mixer.fader_{c.lower()}",
        T[f"cap{c}"],
        s,
        f"Channel fader {c}",
        label=c,
        slot=dict(x=sx, y0=213.9, y1=266.2, w=2.2),
    )
    mx = dict(C=157.26, A=196.35, B=303.53, D=342.61)[c]
    P.put(
        "meter_lens",
        f"mixer.level_{c.lower()}",
        (art(mx, "middle of the window", 0.15, "MIX_D"), art(96.77, "middle of the window", 0.15)),
        s,
        f"Level, channel {c}",
        leds=dict(count=11, pitch=6.49, y0=64.3, columns=[mx], w=1.3, d=4.75, colors=["#f08c28"] * 3 + ["#2aa6e0"] * 8),
    )
for k, n, l in (
    ("main", "MAIN level", "MAIN"),
    ("booth", "BOOTH level", "BOOTH"),
    ("cuemix", "CUE MIX", "CUE MIX"),
    ("cuevol", "CUE VOL", "CUE VOL"),
):
    P.put("knob_small", f"mixer.{k}", T[k + "ring"], "mixer", n, label=l)
P.put("encoder_browse", "mixer.tempo", T["temporing"], "mixer", "TEMPO", label="TEMPO")
P.put("key_square", "mixer.snap", T["snap"], "mixer", "S (snap)", cap_text="S", light="#2a8cff")
P.put("key_square", "mixer.quant", T["quant"], "mixer", "Q (quantize)", cap_text="Q", light="#2a8cff")
P.put("key_mode", "mixer.aux", T["aux"], "mixer", "AUX", cap_text="AUX", light="#22d653")
for k, x in (("mmL", 230.75), ("mmR", 269.13)):
    P.put(
        "meter_main",
        f"mixer.main_level_{k[-1].lower()}",
        T[k],
        "mixer",
        f"Main level {k[-1]}",
        leds=dict(count=5, pitch=3.64, y0=23.94, columns=[x], w=1.3, d=1.5, colors=["#f08c28"] + ["#2aa6e0"] * 4),
    )
P.put(
    "cross_cap",
    "mixer.crossfader",
    (art(249.6, "middle of the scale is 250.3; the cap is drawn here", 0.3), art(296.1, "middle of the cap", 0.3)),
    "mixer",
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=295.25, x0=225.4, x1=274.5, w=2.1),
)
rz = lambda x, z, how="middle", tol=0.25: (rear(x, how, tol), rear(z, how, tol))
for k, part, n in (
    ("main_r", "rca_red", "MAIN OUT right, RCA"),
    ("main_l", "rca_white", "MAIN OUT left, RCA"),
    ("line_r", "rca_red", "AUX LINE right, RCA"),
    ("line_l", "rca_white", "AUX LINE left, RCA"),
):
    P.put(part, f"rear.{k}", (R[k + "_ring"].x, R[k + "_ring"].y), "rear", n, face="rear")
P.put("xlr_male", "rear.xlr_r", R["xlr_r_outer"], "rear", "MAIN OUT right, XLR", face="rear")
P.put("xlr_male", "rear.xlr_l", R["xlr_l_outer"], "rear", "MAIN OUT left, XLR", face="rear")
P.put("jack_trs", "rear.booth_r", R["booth_r_outer"], "rear", "BOOTH OUT right", face="rear")
P.put("jack_trs", "rear.booth_l", R["booth_l_outer"], "rear", "BOOTH OUT left", face="rear")
P.put("jack_trs", "rear.mic", R["mic_outer"], "rear", "AUX MIC", face="rear", label="MIC")
P.put("kensington", "rear.lock", R["lock"], "rear", "Security slot", face="rear")
P.put("usb_b", "rear.usb", R["usb_plate"], "rear", "USB", face="rear", label="USB")
P.put("dc_jack", "rear.dc", R["dc_plate"], "rear", "Power supply", face="rear", label="POWER")
P.put("power_button", "rear.power", R["power_outer"], "rear", "ON / OFF", face="rear", label="ON / OFF")
P.put("jack_mini", "front.phones_mini", F["mini_outer"], "front", "PHONES 3.5 mm", face="front", label="PHONES")
P.put("jack_trs", "front.phones", F["phones_outer"], "front", "PHONES 6.35 mm", face="front")

# ---- printing --------------------------------------------------------------------------------------------------------------
WHITE, CYAN, ORANGE = "#e8e8e8", "#35a6b8", "#e0892f"


def say(t, x0, y0, x1, y1, src="TOP", color=WHITE, **k):
    P.print(
        "printed_text",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        src,
        text=t,
        size_mm=round(abs(y1 - y0), 2),
        color=color,
        **k,
    )


def line(x0, y0, x1, y1, src="TOP", color=WHITE, **k):
    P.print(
        "printed_line",
        [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)],
        src,
        color=color,
        line_mm=round(min(abs(x1 - x0), abs(y1 - y0)), 2),
        **k,
    )


def ring(s, color, gap=1.3, foot=25, src="TOP", w=0.62, open_left=False):
    x, y, r = round(float(s.x), 2), round(float(s.y), 2), float(s.w) / 2
    g = math.degrees(math.asin(gap / 2 / r)) if gap else 0
    arcs = (
        [dict(a0=round(g, 1), a1=180 - foot), dict(a0=-180 + foot, a1=round(-g, 1))]
        if gap
        else [dict(a0=-180 + foot, a1=180 - foot)] if foot else [dict(a0=0, a1=360)]
    )
    if open_left:
        arcs = [dict(a0=-60, a1=240)]
    P.print(
        "printed_arc",
        [round(x - r, 2), round(y - r, 2), round(x + r, 2), round(y + r, 2)],
        src,
        centre=[x, y],
        r_outer=round(r, 2),
        w_centre=w,
        w_ends=w,
        color=color,
        arcs=arcs,
        note="ring round the knob",
    )


for n, dx in (("L", 0.0), ("R", DX)):
    for i in range(4):
        ring(T[f"{n}fxring{i + 1}"], ORANGE)
    ring(T[n + "browsering"], WHITE, gap=0, foot=0)
    ring(T[n + "loopring"], WHITE, gap=0, open_left=True)
    line(36.3 + dx, 153.95, 41.25 + dx, 154.55)
    say("BROWSE", *((41.15, 144.75, 52.65, 147.35) if n == "L" else (391.65, 144.05, 403.25, 146.75)))
    say("LOOP", 101.15 + dx, 144.65, 108.25 + dx, 147.35)
    say("TRANSPORT", 66.85 + dx, 278.05, 82.95 + dx, 280.75)
    line(13.75 + dx, 279.15, 65.15 + dx, 279.75)
    line(84.65 + dx, 279.15, 135.95 + dx, 279.75)
    line(56.75 + dx, 149.95, 57.45 + dx, 158.45)
    line(92.35 + dx, 149.95, 92.95 + dx, 158.45)
for c, letter in (("C", (156.4, 159.8)), ("A", (194.6, 198.3)), ("B", (302.2, 305.7)), ("D", (341.0, 344.4))):
    X = XC[c]
    say(c, letter[0], 26.7, letter[1], 32.7, "MIX_D")
    ring(T[f"gainring{c}"], WHITE)
    say("GAIN", X - 3.1, 38.5, X + 3.1, 41.15)
    for k, y, w in (("hi", 78.55, 1.25), ("mid", 108.75, 2.5), ("low", 138.65, 2.9)):
        ring(T[f"{k}ring{c}"], WHITE)
        say(k.upper(), X - w, y, X + w, y + 2.6)
        say("+", X + 3.97, y - 2.8, X + 5.77, y - 1.0)
        line(X - 5.9, y - 2.1, X - 4.1, y - 1.7)
    ring(T[f"filterring{c}"], ORANGE)
    say("LPF", X - 7.9, 169.95, X - 4.4, 171.85, color=ORANGE)
    say("HPF", X + 4.0, 169.95, X + 7.5, 171.85, color=ORANGE)
    fx = dict(C=(173.95, 182.85), A=(212.45, 221.45), B=(278.85, 287.85), D=(317.15, 326.15))[c]
    say("FILTER", fx[0], 177.35, fx[1], 179.85, color=ORANGE)
    say(c, X - 0.78, 203.8, X + 0.78, 206.45)
    line(X - 11.5, 204.85, X - 2.3, 205.45)
    line(X + 2.3, 204.85, X + 11.5, 205.45)
    a, b, e, f, r0, r1 = dict(
        C=(160.75, 165.25, 179.35, 183.85, 170.11, 174.59),
        A=(199.65, 204.15, 218.15, 222.65, 208.96, 213.44),
        B=(276.85, 281.35, 295.35, 299.85, 286.19, 290.61),
        D=(315.75, 320.35, 334.35, 338.85, 325.11, 329.60),
    )[c]
    for i in range(1, 14):
        y = 216.2 + 3.236 * i
        line(a, y - 0.2, b, y + 0.2)
        line(e, y - 0.2, f, y + 0.2)
    for p in ([[a, 216.2], [r0, 216.2], [r0, 261.5], [a, 261.5]], [[f, 216.2], [r1, 216.2], [r1, 261.5], [f, 261.5]]):
        P.print(
            "printed_lines",
            [min(q[0] for q in p), 216.0, max(q[0] for q in p), 261.7],
            "TOP",
            points=p,
            line_mm=0.45,
            color=WHITE,
            note="bracket round the fader scale",
        )
for k, y, w in (
    ("main", 39.15, 3.35),
    ("booth", 84.85, 4.4),
    ("tempo", 119.55, 4.6),
    ("cuemix", 146.95, 5.65),
    ("cuevol", 177.85, 5.65),
):
    say(
        dict(main="MAIN", booth="BOOTH", tempo="TEMPO", cuemix="CUE MIX", cuevol="CUE VOL")[k],
        249.88 - w,
        y,
        249.88 + w,
        y + 2.6,
        color=CYAN,
    )
    ring(T[k + "ring"], CYAN, gap=1.3 if k == "cuemix" else 0, foot=0 if k == "tempo" else 25)
for x in (231.95, 267.9):
    for y0, y1 in ((65.35, 118.35), (129.05, 181.15)):
        line(x - 0.28, y0, x + 0.28, y1, color=CYAN)
for i in range(1, 16):
    x = 229.2 + 2.642 * i
    if i != 8:
        line(x - 0.2, 288.6, x + 0.2, 293.1)
        line(x - 0.2, 297.7, x + 0.2, 302.2)
for p in (
    [[229.2, 283.95], [229.2, 293.29], [271.47, 293.29], [271.47, 283.95]],
    [[229.2, 304.45], [229.2, 297.54], [271.47, 297.54], [271.47, 304.45]],
):
    P.print(
        "printed_lines",
        [229.0, min(q[1] for q in p), 271.7, max(q[1] for q in p)],
        "TOP",
        points=p,
        line_mm=0.45,
        color=WHITE,
        note="bracket round the crossfader scale",
    )
say("◄", 216.25, 294.25, 219.05, 296.95, color="#a9adb2")
say("►", 281.15, 294.15, 283.85, 297.05, color="#a9adb2")
for x in (192.43, 308.19):
    line(x - 0.31, 20.4, x + 0.31, 187.0, "VMIX", note="line between two channels")
for t, a, b in (("SHIFT", 21.45, 30.05),):
    say(t, a, 289.85, b, 292.65, level=0.9) if False else None


def back(t, x0, x1, z0, z1, **k):
    say(t, x0, z0, x1, z1, "REAR_D", face="rear", **k)


for t, *q in (
    ("MAIN OUT", 310.83, 323.83, 38.8, 41.4),
    ("BOOTH OUT", 225.25, 240.33, 38.8, 41.4),
    ("AUX", 170.08, 175.33, 38.8, 41.4),
    ("USB", 53.67, 58.42, 38.8, 41.4),
    ("POWER", 21.83, 31.58, 38.8, 41.4),
    ("ON / OFF", 12.0, 23.67, 33.7, 36.35),
    ("MIC", 190.0, 194.92, 26.4, 29.0),
    ("LINE", 160.0, 165.92, 26.35, 29.0),
    ("R", 359.17, 360.58, 26.4, 29.0),
    ("L", 342.33, 343.33, 26.4, 29.0),
    ("R", 326.75, 328.08, 26.4, 29.0),
    ("L", 268.08, 269.17, 26.4, 29.0),
    ("R", 242.25, 243.5, 26.4, 29.0),
    ("L", 222.33, 223.33, 26.4, 29.0),
    ("R", 170.83, 172.17, 26.4, 29.0),
    ("L", 154.0, 155.08, 26.4, 29.0),
):
    back(t, *q)
for a, b in (
    (324.67, 366.83),
    (267.83, 309.83),
    (240.83, 248.67),
    (216.83, 224.33),
    (176.0, 197.92),
    (146.5, 168.58),
    (32.08, 43.83),
    (8.33, 21.08),
    (59.08, 62.17),
    (49.75, 52.83),
):
    line(a, 39.94, b, 40.35, "REAR_D", face="rear")
P.print("printed_icon", [83.42, 26.35, 85.83, 29.85], "REAR_D", face="rear", icon="padlock (draw a plain one)", color=WHITE)
say("PHONES", 438.83, 33.85, 449.92, 36.6, "FRONT_D", face="front")
line(424.17, 31.76, 464.75, 32.26, "FRONT_D", face="front")
P.brand([6.05, 3.45, 94.95, 10.75], "TOP", "maker logo and product name")
P.brand([485.05, 3.35, 495.35, 10.85], "TOP", "maker logo")
P.brand([453.92, 14.02, 489.33, 39.69], "REAR_D", "maker logo", face="rear")
P.brand([11.0, 13.93, 173.33, 37.76], "FRONT_D", "software logo", face="front")

# ---- words -----------------------------------------------------------------------------------------------------------------
P.gaps = [
    "First version: heights come from the straight-on render and are still to be proved on angled photos.",
    "Not looked for yet: left, right, bottom, inside and angle pictures.",
]
P.brief = dict(
    summary="Black four-channel controller without jog wheels: two decks with a colour display, eight pads and a touch strip each, a mixer between them.",
    start_from="The Traktor Kontrol S8 packet: the same maker, the same knobs, caps, pads, display and touch strip.",
    new_shapes=["Display glass with eight small keys.", "Touch strip with a row of 25 lights."],
)
P.play = ["PLAY, CUE, SYNC, SHIFT: transport of the deck."]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
