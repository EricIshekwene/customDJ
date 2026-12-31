"""Vestax VCI-380 packet. Run from the packet folder:  python3 tools/packet.py
It needs the private raw folder $RAW_ROOT/vestax-vci-380/ (see sources.json).

Where the numbers come from: no manual or service drawing could be opened, so the layout is read from one straight-on picture of the
top (TOP), one of the front wall (FRONT) and one of the rear wall (REAR), all three scaled by the published width of 427 mm. The three
cameras were solved together (all marks within 1.3 px), which gives every height above the top face twice, from the front and from the
rear. A raised piece looks shifted outward on the top picture; lift() moves it back with the solved camera distance."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-vci-380"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    "sera_vestax-vci-380-top-down-flat-xl.jpg",
    title="Serato hardware page: straight-on top, black unit, lights on, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "FRONT", "sera_vestax-vci-380-front-xl.jpg", title="Serato hardware page: straight-on front, 1800 px", tag="photo", tol=0.3
)
P.source(
    "REAR", "sera_vestax-vci-380-reverse-xl.jpg", title="Serato hardware page: straight-on rear, 1800 px", tag="photo", tol=0.3
)
P.source("HERO", "sera_vestax-vci-380-hero-shot-xl.jpg", title="Serato hardware page: the same top on a dark ground")
P.source(
    "ANGLE",
    "djtechtools_VCI-380_45R.jpg",
    title="DJ TechTools article: three-quarter view from the front right, lights off, 1200 px",
    tag="photo",
    tol=0.4,
)
P.source("COVER", "djtechtools_cover-shot_VCI-380.jpg", title="DJ TechTools article: three-quarter view, lights on, 640 px")
P.source(
    "COLORS",
    "djtechtools_colors.jpg",
    title="DJ TechTools article: the unit from above in three colours, 1200 px",
    tag="photo",
    tol=0.4,
)
P.source(
    "DJTT",
    "djtechtools_vestax-vci-380-new-controller-for-itch.html",
    title="DJ TechTools, 17 March 2012: the maker's press text with size, weight, power and feature list",
    kind="page",
)
P.source("SERATO", "page/serato_vestax-vci-380.html", title="Serato hardware page: feature list", kind="page")
P.source("VDJ", "virtualdj_hwp_vestax_vesvci380.png", title="VirtualDJ hardware list: straight-on top, lights off, 800 px")
P.source("DREAR", "djtechtools_VCI-380_rear.jpg", title="DJ TechTools article: straight-on rear, smaller copy")
P.source("DFRONT", "djtechtools_VCI-380_front.jpg", title="DJ TechTools article: straight-on front, smaller copy")
T, F, R = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT"), P.drawing("work/rear.json", "REAR")
FIT = "TOP+FRONT+REAR"
WHITE, GREY, GREEN, RED = "#f2f3ee", "#706f70", "#4c8e64", "#cc0006"

# ---- places on the top picture, moved back for the height of the piece ---------------------------------------------------------
NADIR, FAR = (203.8, 153.5), 1609.0  # the spot straight under the camera of the top picture, and its distance (solved, +-150)


def k_of(h):
    return (FAR - float(h)) / FAR


def lift(q, h, tol=0.3):
    how = f"{q.name} on the straight top picture, moved back for its height of {float(h):g} mm"
    return (
        photo(NADIR[0] + (float(q.x) - NADIR[0]) * k_of(h), "TOP", how, tol),
        photo(NADIR[1] + (float(q.y) - NADIR[1]) * k_of(h), "TOP", how, tol),
    )


def lift_box(b, h):
    """a rectangle [x0, y0, x1, y1] read on the picture for something printed h mm above the top face"""
    k = k_of(h)
    return [round(NADIR[i % 2] + (v - NADIR[i % 2]) * k, 2) for i, v in enumerate(b)]


def size(v, h, tol=0.2, what=None):
    return photo(float(v) * k_of(h), "TOP", what or f"{v.how}, corrected for its height", tol)


ph = lambda v, what, tol=0.3, src=FIT: photo(v, src, what, tol)
dz = lambda z: round(z - float(H), 2)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W = pub(427.0, "DJTT", "published size 427 (W) x 304 (D) x 60 (H) mm, knobs included")
D = ph(290.4, "rear face to front face of the case on the top picture, scaled by the width", 0.5, "TOP")
H = ph(39.2, "desk to the top face: mean of the front and the rear picture", 0.2, "FRONT+REAR")
FOOT = ph(2.0, "feet below the black panel, front and rear picture", 0.15, "FRONT+REAR")
WL, DL, Hf = float(W), float(D), float(H)
P.identity = dict(
    brand="Vestax",
    model="VCI-380",
    maker="Vestax Corporation",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2012, "DJTT", "article with the maker's press text, 17 March 2012"),
    status="discontinued",
    naming='Show it as "in the style of a 2-channel DJ controller with a pad module on each deck"; never as the maker\'s product.',
    colours=["black faceplate, silver case (standard)", "red faceplate", "silver faceplate"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(13.0, "corner of the case seen from above", 0.5, "TOP"),
    published=dict(
        width_mm=W,
        depth_mm=pub(304.0, "DJTT", "knobs included: from the rear face of the case to the tips of the two front knobs"),
        height_mm=pub(60.0, "DJTT", "knobs included: from the desk to the top of the tall knobs"),
        weight_kg=pub(3.5, "DJTT"),
    ),
    measured=dict(
        rim_width_mm=ph(
            2.2, "bright rim round the faceplate, mean of four sides (2.42 left, 2.15 right, 1.92 rear, 2.35 front)", 0.3, "TOP"
        ),
        front_knob_tips_y_mm=ph(302.3, "tips of the two front knobs", 0.6, "TOP"),
        rear_knob_tips_y_mm=ph(-12.1, "tips of the five rear knobs", 0.6, "TOP"),
        tallest_knob_above_desk_mm=ph(58.0, "TRIM, HIGH, MID, LOW and MASTER knobs", 0.3),
    ),
    feet=dict(count=4, dia_mm=14.2, centres_mm=None, note="how far they stand from the front and rear edge is not visible"),
    engine=dict(
        body_color="#b4b5b8",
        face_color="#17171a",
        top_color="#1d1d1f",
        legend_color=WHITE,
        legend_dim_color="#d9dad4",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material="metal (maker: robust metal body)",
        finish="silver, fine sand-blasted look, satin",
        color="#b4b5b8",
        src="REAR",
    ),
    dict(part="faceplate", material="metal sheet (est)", finish="black, matt, white and red print", color="#1d1d1f", src="TOP"),
    dict(part="wall panels", material="metal sheet (est)", finish="black, satin", color="#17171a", src="FRONT"),
    dict(part="pad module", material="plastic (est)", finish="black, fine matt texture", color="#2e2e30", src="TOP"),
    dict(part="jog ring", material="clear acrylic", finish="polished, smoky blue-grey", color="#5a6573", src="ANGLE"),
]
P.specs = dict(
    power="mains adaptor SDC-7, DC 7.5 V 1000 mA (printed on the rear)",
    usb="USB type B",
    audio="24 bit / 48 kHz, two channels in, master and booth out",
    weight_kg=pub(3.5, "DJTT"),
    pads="16 FSR pads with velocity and aftertouch",
    jog="touch top, 5 1/3 inch, torque adjustable with the centre dial, ring of LEDs shows the playing position",
    strip="one touch strip for each deck",
    software="Serato ITCH, later Serato DJ",
    works_without_computer="yes, as a two-channel mixer",
    crossfader="can be replaced by the maker's digital crossfader CFX-2",
    option="19 inch rack ears",
)
P.io = [
    dict(panel="rear", what="MIC 2, 6.35 mm jack, with level knob", count=1),
    dict(panel="rear", what="MIC 1, XLR female, with level knob", count=1),
    dict(panel="rear", what="INPUT A and INPUT B, RCA pairs, each with PRE-TRIM knob and PHONO/LINE push switch", count=2),
    dict(panel="rear", what="ground post", count=1),
    dict(panel="rear", what="BOOTH OUT, RCA pair, with level knob", count=1),
    dict(panel="rear", what="MASTER OUT (BAL.), XLR male L and R", count=2),
    dict(panel="rear", what="DC 7.5 V in, power switch, USB type B, lock slot", count=1),
    dict(panel="front", what="phones, 3.5 mm jack and 6.35 mm jack", count=2),
]
P.check("depth: rear face to the tips of the front knobs", 302.3, 304.0, "TOP against DJTT", 1.0)
P.check("height with knobs (the published figure is a round number)", 58.0, 60.0, "FRONT+REAR against DJTT", 3.5)
P.check("jog wheel: acrylic ring against the published 5 1/3 inch", 136.2, 135.5, "TOP+FRONT against DJTT", 1.0)
P.check(
    "scale of the rear picture: distance of the two RCA sockets of a pair against the maker's sheet of a double socket (shared part rca_jack_pcb_stacked_pair_rcj22)",
    14.1,
    14.0,
    "REAR",
    1.5,
)
P.check(
    "scale of the front picture: bore of the 6.35 mm jack against the maker's sheet of such a jack (shared part jack_6_35_enclosed_switchcraft_hidjax)",
    6.49,
    6.35,
    "FRONT",
    3.0,
)

# ---- 3. case pieces --------------------------------------------------------------------------------------------------------
Z0 = 1.6  # lowest point of the case, the chamfered foot of the four corner posts
SET = ph(
    5.0, "from the outer face of the frame to the black wall panel", 0.8, "ANGLE+FRONT"
)  # proved on the solved angled picture, see the cameras
THK = est(1.5, "usual sheet for a wall panel; its edge is not visible", 0.5)
OX, OZ = 12.9, 35.1  # window of the frame at its outer face: distance from the end, height of its upper edge
IX, IZ = 15.3, 29.7  # the same where the bevel meets the black panel
up = lambda z: round(z - Z0, 2)
s, t = float(SET), float(THK)


def frame():
    """the silver case as solids, x and y from its middle, height from its lowest point"""
    out = [dict(inset=[[4.8, 0], [0.57, up(7.5)], [0, up(38.3)], [0.9, up(Hf)]], w=WL, d=DL, r=13.0)]
    wide = {"y": WL - 2 * OX, "x": DL - 2 * OX}
    for side in (-1, 1):  # windows in the front and rear wall and in both ends
        out.append(dict(box=[wide["y"], 2 * (s + t), up(OZ) + 5], at=[0, side * DL / 2, -5], cut=True))
        out.append(dict(box=[2 * (s + t), wide["x"], up(OZ) + 5], at=[side * WL / 2, 0, -5], cut=True))
    out.append(dict(box=[WL - 4.4, DL - 4.4, 12], r=10.8, at=[0, 0, up(Hf) - 1.5], cut=True))
    for side in (-1, 1):
        for half, long, turn in ((DL / 2, wide["y"], 90), (WL / 2, wide["x"], 0)):  # bevel under the top bar
            a, b, c = side * half, side * (half - s), side * (half - s - t)
            out.append(
                dict(
                    pts=[
                        [round(q, 2), round(z, 2)]
                        for q, z in ((a, up(OZ) + 0.05), (a, up(OZ)), (b, up(IZ)), (c, up(IZ)), (c, up(OZ) + 0.05))
                    ],
                    d=long,
                    turn=turn,
                )
            )
    e = IX - OX
    for sx in (-1, 1):
        for sy in (-1, 1):  # bevels at the corner posts, seen from above
            x0, x1, yf = sx * (WL / 2 - OX), sx * (WL / 2 - IX), sy * DL / 2
            out.append(
                dict(
                    xy=[
                        [round(x0, 2), round(yf, 2)],
                        [round(x1, 2), round(yf - sy * s, 2)],
                        [round(x1, 2), round(yf - sy * (s + t), 2)],
                        [round(x0, 2), round(yf - sy * (s + t), 2)],
                    ],
                    h=up(OZ),
                    at=[0, 0, 0],
                )
            )
            y0, y1, xf = sy * (DL / 2 - OX), sy * (DL / 2 - IX), sx * WL / 2
            out.append(
                dict(
                    xy=[
                        [round(xf, 2), round(y0, 2)],
                        [round(xf - sx * s, 2), round(y1, 2)],
                        [round(xf - sx * (s + t), 2), round(y1, 2)],
                        [round(xf - sx * (s + t), 2), round(y0, 2)],
                    ],
                    h=up(OZ),
                    at=[0, 0, 0],
                )
            )
    return out


P.part(
    "case_frame",
    "Case, silver frame",
    "chassis",
    dict(
        w=W,
        d=D,
        h=ph(Hf - Z0, "lowest point of the corner posts to the top face", 0.25, "FRONT+REAR"),
        corner_r=ph(13.0, "outer corner seen from above", 0.5, "TOP"),
    ),
    look=dict(type="chassis"),
    dims=dict(
        rim_w=ph(2.2, "bright rim round the faceplate", 0.3, "TOP"),
        rim_chamfer=ph(0.9, "upper outer edge, z 38.3 to 39.2", 0.2, "FRONT+REAR"),
        top_bar_face_h=ph(3.2, "upright face of the bar over the windows, z 35.1 to 38.3", 0.2, "FRONT+REAR"),
        window_edge_from_end=ph(OX, "outer edge of the window in the front and rear wall", 0.3, "FRONT+REAR"),
        window_top_z=ph(OZ, "outer upper edge of the window", 0.2, "FRONT+REAR"),
        window_inner_edge_from_end=ph(IX, "where the bevel meets the black panel", 0.3, "FRONT+REAR"),
        window_inner_top_z=ph(IZ, "where the bevel meets the black panel", 0.2, "FRONT+REAR"),
        window_depth=SET,
        post_lean=ph(0.57, "the ends lean in by this much from z 38.3 to z 7.5", 0.2, "FRONT+REAR"),
        post_foot_chamfer_run=ph(4.2, "foot of the corner posts, from (0.57, 7.5) to (4.8, 1.6)", 0.3, "FRONT+REAR"),
        pocket_w=ph(WL - 4.4, "opening for the faceplate", 0.5, "TOP"),
        pocket_d=ph(DL - 4.4, "opening for the faceplate", 0.5, "TOP"),
        pocket_corner_r=ph(10.8, "corner of the faceplate", 0.5, "TOP"),
        pocket_depth=est(1.5, "as deep as the faceplate is thick, both lie level", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=frame(),
        base="lowest point of the corner posts, 1.6 mm above the desk",
        c="photo",
        src="FRONT+REAR+TOP",
        tol=0.3,
    ),
    material="metal, one piece or a welded frame (maker: robust metal body)",
    colour="#b4b5b8",
    finish="silver, fine sand-blasted look, satin; the upper edge has a bright polished-looking chamfer",
    detail=[
        "It is a frame: a 4 mm high bar runs round the top, four corner posts go down to the desk, and between the posts each wall has a wide window.",
        "Each window has a bevel at the top and at the posts that leads 5 mm inward to a black wall panel; the bevels meet in mitred corners.",
        "The lower end of each post is cut away at an angle, all the way round the corner.",
        "At the rear the bevel over the window is cut away in round notches for the three XLR sockets and their upper screws (up to z 34.3).",
        "The faceplate lies level in the frame, so from above you see a 2.2 mm bright rim.",
    ],
    refs=[
        ("REAR", "frame, bevel and post with its chamfered foot"),
        ("FRONT", "frame from the front"),
        ("ANGLE", "corner post, bevel and right end"),
        ("TOP", "rim from above"),
        ("COVER", "all of the frame"),
    ],
    build=[
        "Rounded box 427 x 290.4 mm, corner radius 13 mm, with the inset profile (chamfer at the top, lean of the ends, chamfered foot).",
        "Cut the four windows and the pocket for the faceplate.",
        "Add the bevel under the bar and at the posts, mitred in the corners.",
        "Cut the six round notches in the rear bevel for the XLR sockets and their screws.",
    ],
    unknown=["wall thickness and inner ribs: no inside picture", "both ends are seen only at a grazing angle"],
)
GAPX = ph(16.3, "end of the rear panel; a bright gap line 1 mm wide lies between it and the frame", 0.4, "REAR")
FP = dict(w=WL - 2 * IX, z0=2.0, z1=IZ)


def panel_solids(marks):
    """black sheet, x from the middle, y down from the middle, with very shallow pressed fields (their outline as x, z on the wall)"""
    zc = (FP["z0"] + FP["z1"]) / 2
    a, b, c, d = -FP["w"] / 2, FP["w"] / 2, -(FP["z1"] - FP["z0"]) / 2, (FP["z1"] - FP["z0"]) / 2
    outline = [[round(a, 2), round(c, 2)], [round(b, 2), round(c, 2)], [round(b, 2), round(d, 2)], [round(a, 2), round(d, 2)]]
    field = [[[round(x - WL / 2, 2), round(zc - z, 2)] for x, z in m] for m in marks]
    return [dict(xy=outline, h=round(t - 0.4, 2)), dict(xy=outline, holes=field, h=0.4, at=[0, 0, round(t - 0.4, 2)])]


FIELD_L = [(31, 7.3), (33.4, 16), (36.5, 21.5), (41.5, 24.5), (135, 24.5), (141, 18.5), (147, 7.5)]
FIELD_R = [(280.2, 7.3), (284, 15), (288, 20.5), (294, 24.5), (385, 24.5), (391, 20), (396, 8)]
P.part(
    "front_panel",
    "Front wall panel",
    "panel",
    dict(
        w=ph(FP["w"], "between the bevels of the frame", 0.4, "FRONT"),
        d=ph(FP["z1"] - FP["z0"], "height of the panel, z 2.0 to 29.7", 0.3, "FRONT"),
        h=THK,
    ),
    look=dict(type="panel"),
    dims=dict(
        behind_frame_face=SET,
        field_depth=est(0.4, "two pressed fields round the controls; only a faint edge shows", 0.3),
        field_left_x0=ph(31.0, "left field, foot of its slanted end", 0.8, "FRONT"),
        field_left_x1=ph(147.0, "left field, foot of its slanted end", 0.8, "FRONT"),
        field_right_x0=ph(280.2, "right field, foot of its slanted end", 0.8, "FRONT"),
        field_right_x1=ph(396.0, "right field, foot of its slanted end", 0.8, "FRONT"),
        field_top_z=ph(24.5, "upper edge of both fields", 0.6, "FRONT"),
    ),
    profile=dict(
        kind="solids", solids=panel_solids([FIELD_L, FIELD_R]), base="back of the sheet", c="photo", src="FRONT", tol=0.8
    ),
    material="metal sheet (est)",
    colour="#17171a",
    finish="black, satin, no printing: all names of the front controls are printed on the faceplate above them",
    detail=[
        "Two very shallow pressed fields lie round the four trimmers and round the headphone controls.",
        "A slightly lighter band runs along the lower edge, z 4 to 7.8.",
    ],
    refs=[("FRONT", "straight on"), ("ANGLE", "both fields at an angle"), ("DFRONT", "straight on, smaller copy")],
    build=[
        "Flat sheet behind the window of the frame.",
        "Press the two fields in.",
        "Holes for four trimmers, two knobs and two jacks.",
    ],
    unknown=["thickness", "exact depth of the two fields"],
)
P.part(
    "rear_panel",
    "Rear wall panel",
    "panel",
    dict(w=ph(410.2 - 16.3, "x 16.3 to 410.2", 0.4, "REAR"), d=ph(IZ - 4.5, "height, z 4.5 to 29.7", 0.3, "REAR"), h=THK),
    look=dict(type="panel"),
    dims=dict(
        behind_frame_face=SET, gap_at_ends=ph(1.0, "bright line between the panel and the frame at both ends", 0.3, "REAR")
    ),
    material="metal sheet (est)",
    colour="#24242a",
    finish="black, satin, light grey print",
    detail=["Three fine printed upright lines divide it: mic, inputs and booth, master and power."],
    refs=[("REAR", "straight on"), ("DREAR", "straight on, smaller copy")],
    build=[
        "Flat sheet behind the window of the frame.",
        "Holes for every socket, knob and key of assembly.json.",
        "Print in light grey.",
    ],
    unknown=["thickness"],
)
P.part(
    "end_panel",
    "End wall panel",
    "panel",
    dict(
        w=est(DL - 2 * IX, "taken as at the front: the window of the ends is seen only from above", 6),
        d=est(IZ - 2.0, "taken as at the front", 2),
        h=THK,
    ),
    look=dict(type="panel"),
    dims=dict(behind_frame_face=est(5.0, "taken as at the front", 2)),
    material="metal sheet (est)",
    colour="#17171a",
    finish="black, satin (taken as at the front)",
    detail=[
        "The angled pictures show that each end is cut away between its two posts like the front; the panel behind it lies in the shade of the bar and cannot be seen."
    ],
    refs=[
        ("ANGLE", "right end: the post ends, then the wall is cut away under the bar"),
        ("COVER", "the same on the lit picture"),
    ],
    build=["Flat sheet behind the window of the end."],
    unknown=["whether it has vents or a lock slot: no picture of an end was found"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "panel",
    dict(
        w=ph(410.2 - 16.3, "dark strip under the rear panel", 0.5, "REAR"),
        d=est(DL - 2 * 5.0, "between the two wall panels", 4),
        h=est(1.2, "usual sheet", 0.5),
    ),
    look=dict(type="panel"),
    dims=dict(edge_h=ph(2.3, "its upturned edge under the rear panel, z 2.2 to 4.5", 0.3, "REAR"), above_desk=FOOT),
    material="metal sheet (est)",
    colour="#1b1817",
    finish="black, matt",
    detail=["Only its upturned edge can be seen, as a slightly darker strip under the rear panel."],
    refs=[("REAR", "dark strip under the rear panel"), ("DREAR", "the same, smaller copy")],
    build=["Flat sheet with an edge turned up at the rear."],
    unknown=["screws, vents and label: no picture of the bottom was found"],
)
P.part(
    "top_cover",
    "Faceplate (top cover)",
    "plate",
    dict(
        w=ph(WL - 4.4, "between the bright rims", 0.5, "TOP"),
        d=ph(DL - 4.4, "between the bright rims", 0.5, "TOP"),
        h=est(1.5, "usual metal faceplate", 0.5),
        corner_r=ph(10.8, "corner inside the rim", 0.5, "TOP"),
    ),
    look=dict(type="plate"),
    dims=dict(
        screw_count=ph(11, "counted from above", 0, "TOP"),
        edge_line=ph(0.7, "a slightly lighter band along its edge: small bevel or gap", 0.3, "TOP"),
    ),
    material="metal sheet (est); sold on its own in black, silver and red",
    colour="#1d1d1f",
    finish="matt black, white and red screen print",
    detail=[
        "One flat plate over the whole top, held by 11 black pan-head screws.",
        "It lies level with the rim of the frame.",
        "The pad modules stand on it; what it looks like under them is not visible.",
        "Sold on its own in three colours, so it can be lifted off once the knobs, caps and screws are removed.",
    ],
    refs=[
        ("TOP", "outline, screws and all printing"),
        ("ANGLE", "surface and rim"),
        ("COLORS", "black, red and silver version"),
        ("VDJ", "the same plate with the lights off"),
    ],
    build=[
        "Flat plate with the corner radius.",
        "Cut one opening for every control from assembly.json.",
        "Screen print in white, grey, green and red.",
    ],
    unknown=["thickness", "openings under the pad modules and the jogs"],
)
FXY = [(22.3, 17.0), (404.4, 17.0), (22.3, 273.4), (404.4, 273.4)]
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ph(14.2, "mean of four sightings: 14.2, 14.1, 14.3, 14.4", 0.3, "FRONT+REAR"), h=FOOT),
    look=dict(type="foot"),
    material="rubber",
    colour="#0d0c0c",
    finish="matt",
    detail=["Low flat discs with upright sides; only their lower 2 mm show under the wall panels."],
    refs=[("REAR", "both rear feet under the wall"), ("FRONT", "both front feet under the wall")],
    build=["Short cylinder with a 0.3 mm edge."],
    unknown=[
        "whether it is round or square: it is only seen from the side",
        "distance from the front and rear edge",
        "how it is fixed",
    ],
)


# ---- screws ----------------------------------------------------------------------------------------------------------------
def pan(d, h, slot, w=0.9):
    """pan head with a cross recess, standing on its own base"""
    r = d / 2
    return [
        dict(
            rz=[
                [0, 0],
                [r, 0],
                [r, round(h * 0.35, 2)],
                [round(r * 0.86, 2), round(h * 0.78, 2)],
                [round(r * 0.55, 2), h],
                [0, h],
            ]
        ),
        dict(box=[slot, w, h], r=0.2, at=[0, 0, round(h * 0.35, 2)], turn=45, cut=True),
        dict(box=[w, slot, h], r=0.2, at=[0, 0, round(h * 0.35, 2)], turn=45, cut=True),
    ]


def screw(id, name, d, h, slot, colour, finish, refs, detail, src):
    P.part(
        id,
        name,
        "screw",
        dict(dia=d, h=h),
        look=dict(type="screw"),
        dims=dict(cross_w=ph(slot, "cross recess from end to end", 0.4, src)),
        profile=dict(
            kind="solids", solids=pan(float(d), float(h), slot), base="the surface it stands on", c="photo", src=src, tol=0.3
        ),
        material="steel",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs,
        build=["Pan head with a cross recess.", "Turn each one to another angle, as real screws are."],
        unknown=["thread, length"],
    )


HEAD = lambda v, t=0.6: est(v, "usual height of a pan head of this width (ISO 7045)", t)
screw(
    "panel_screw",
    "Faceplate screw",
    photo(5.6, "TOP", "mean of 11 screws", 0.2),
    HEAD(1.9),
    3.0,
    "#1a1a1c",
    "black zinc, slightly glossy",
    [("TOP", "eleven screws from above"), ("ANGLE", "screws in the faceplate"), ("VDJ", "the same screws")],
    ["Black, cross recess (Phillips)."],
    "TOP",
)
screw(
    "socket_screw",
    "Screw of a rear socket",
    photo(6.55, "REAR", "mean of 9 screws", 0.25),
    HEAD(2.2),
    3.4,
    "#1c1c1d",
    "black zinc, slightly glossy",
    [("REAR", "nine screws: two at each XLR socket, one at each RCA pair"), ("DREAR", "the same, smaller copy")],
    ["Black, cross recess (Phillips)."],
    "REAR",
)

# ---- the two pad modules ------------------------------------------------------------------------------------------------------
MH = ph(8.1, "upper face of the module above the faceplate", 0.3, "FRONT+REAR+TOP")
MW, MD0, MD1 = 121.1, 2.0, 107.1
MY = [[2.0, 0], [2.0, 5.6], [2.5, 6.2], [7.5, 8.1], [106.4, 8.1], [107.1, 7.4], [107.1, 0]]
mid = (MD0 + MD1) / 2
P.part(
    "pad_module",
    "Pad module",
    "panel",
    dict(w=ph(MW, "width at its foot, x 31.5 to 152.6", 0.4, "TOP"), d=ph(MD1 - MD0, "y 2.0 to 107.1", 0.4, "TOP"), h=MH),
    look=dict(type="panel"),
    dims=dict(
        top_w=ph(117.9, "width of the flat upper face, x 33.1 to 151.0", 0.4, "TOP"),
        side_lean=ph(1.0, "each side leans in by this much", 0.4, "TOP"),
        edge_r=ph(1.3, "rounded edge between the side and the upper face", 0.4, "TOP"),
        rear_slope_run=ph(5.0, "at the rear the upper face bends down, y 7.5 to 2.5", 0.5, "TOP"),
        rear_slope_drop=ph(1.9, "from 8.1 down to 6.2 mm above the faceplate", 0.4, "REAR"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                pts=[[round(y - mid, 2), z] for y, z in MY],
                d=MW,
                turn=90,
                within=dict(inset=[[0, 0], [1.0, 6.4], [1.25, 7.3], [1.6, 8.1]], w=MW, d=2 * (MD1 - MD0), r=0.05),
            )
        ],
        base="top face of the faceplate",
        c="photo",
        src=FIT,
        tol=0.4,
    ),
    material="moulded plastic (est)",
    colour="#2b2b2d",
    finish="black, fine matt texture, a little lighter than the faceplate; white and green print",
    detail=[
        "A raised block that carries four mode keys, the touch strip and eight pads.",
        "Along the rear edge its upper face bends down in a soft slope that catches the light.",
    ],
    refs=[
        ("TOP", "both modules from above"),
        ("ANGLE", "both modules at an angle, lights off"),
        ("REAR", "rear edge over the rim"),
        ("COVER", "the same with the lights on"),
    ],
    build=[
        "Pull the side outline across the width.",
        "Lean the sides in and round the edge.",
        "Openings for four mode keys, the strip and eight pads.",
        "Print on the upper face.",
    ],
    unknown=["how it is fixed: no screw shows from above"],
)


def key(
    id,
    name,
    w,
    d,
    h,
    r,
    colour,
    finish,
    light,
    refs,
    kind="button",
    look=None,
    gap=0.4,
    bevel=0.4,
    detail=(),
    unknown=(),
    z0=0.0,
    solids=None,
    dims=None,
    material="translucent white plastic",
    inside=False,
):
    dm = dict(top_bevel=ph(bevel, "bright edge round the top", 0.2, "TOP"), **(dims or {}))
    if not inside:
        dm.update(
            opening_w=est(float(w) + gap, "dark gap round the key", 0.2),
            opening_d=est(float(d) + gap, "dark gap round the key", 0.2),
        )
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h, corner_r=r),
        look=dict(dict(type="button", style="rect lit_full"), **(look or {})),
        dims=dm,
        profile=dict(kind="solids", solids=solids, base="top face", c="photo", src=FIT, tol=0.3) if solids else None,
        material=material,
        colour=colour,
        finish=finish,
        light=light,
        detail=list(detail),
        unknown=list(unknown),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        build=["Rounded box with a small rounded top edge.", "Cut the opening 0.2 mm larger all round."],
    )


OFF = "Unlit it is milky white (about #e4e8ee); the light glows through the whole key."
K_SRC = "straight front and rear picture: top edge above the rim"
key(
    "key_small",
    "Small square key",
    size(T["back"].w, 1.25),
    size(T["back"].h, 1.25),
    ph(1.25, K_SRC, 0.3),
    ph(0.6, "corner", 0.3, "TOP"),
    "#e9ecf2",
    "satin",
    dict(colour="#f4f6ff", where="whole key"),
    [("TOP", "eight keys from above"), ("ANGLE", "the same at an angle, lights off")],
    detail=[OFF],
)
key(
    "key_long",
    "Long key",
    size(T["area"].w, 1.25),
    size(T["area"].h, 1.25),
    ph(1.25, K_SRC, 0.3),
    ph(0.6, "corner", 0.3, "TOP"),
    "#e9ecf2",
    "satin",
    dict(colour="#f4f6ff", where="whole key; VINYL amber #ffc365"),
    [("TOP", "eight keys from above"), ("ANGLE", "the same at an angle, lights off")],
    detail=[OFF],
)
TW, TD, TH = float(T["A_sync"].w) * k_of(1.7), float(T["A_sync"].h) * k_of(1.7), 1.7
key(
    "key_transport",
    "SYNC, CUE and PLAY key",
    size(T["A_sync"].w, 1.7),
    size(T["A_sync"].h, 1.7),
    ph(TH, K_SRC, 0.3),
    ph(0.8, "corner", 0.3, "TOP"),
    "#b0b8c0",
    "satin frame, dark flat field with the word",
    dict(colour="#f1c79a", where="frame and word; PLAY green #aad5a1"),
    [
        ("TOP", "six keys from above, lit"),
        ("ANGLE", "the same at an angle, lights off"),
        ("COVER", "lit"),
        ("VDJ", "unlit, from above"),
    ],
    look=dict(style="framed"),
    gap=0.6,
    bevel=0.5,
    dims=dict(
        field_w=size(T["A_sync_in"].w, 1.7),
        field_d=size(T["A_sync_in"].h, 1.7),
        frame_w=ph(2.1, "frame round the dark field", 0.2, "TOP"),
    ),
    solids=[
        dict(inset=[[0, 0], [0, 1.2], [0.5, 1.7]], w=round(TW, 2), d=round(TD, 2), r=0.8),
        dict(
            box=[round(float(T["A_sync_in"].w) * k_of(1.7), 2), round(float(T["A_sync_in"].h) * k_of(1.7), 2), 0.06],
            r=0.4,
            at=[0, 0, 1.68],
            colour="#66696a",
        ),
    ],
    detail=[
        "A translucent block; its top carries a dark grey field 19.1 x 11.2 mm, so a 2.1 mm frame and the word glow.",
        "Unlit the frame is pale blue-grey (#b0b8c0) and the field #6b7476.",
    ],
)
MKH, PH = ph(9.8, "top of the mode key above the faceplate: 1.7 mm above the module", 0.3, "FRONT+REAR"), ph(
    9.0, "top of the pad above the faceplate: about 0.9 mm above the module", 0.5, "ANGLE"
)
IN = dict(rises_above_module=None)
key(
    "key_mode",
    "Pad mode key",
    size(T["A_hotcue"].w, 9.8),
    size(T["A_hotcue"].h, 9.8),
    MKH,
    ph(0.8, "corner", 0.3, "TOP"),
    "#e4eaee",
    "satin, soft bevel all round",
    dict(colour="#8cef83", where="whole key"),
    [
        ("TOP", "eight keys from above, HOT CUE lit green"),
        ("ANGLE", "the same at an angle, lights off"),
        ("COVER", "HOT CUE lit"),
    ],
    bevel=0.7,
    inside=True,
    detail=[OFF, "It stands in the pad module: 8.1 mm of its height are inside the module, 1.7 mm show."],
    dims=dict(
        rises_above_module=ph(1.7, "seen in the straight rear and front picture", 0.3, "FRONT+REAR"),
        module_opening_w=est(18.6, "dark gap round the key", 0.2),
        module_opening_d=est(8.0, "dark gap round the key", 0.2),
    ),
)
key(
    "pad",
    "Performance pad",
    size(T["A_pad1"].w, 9.0),
    size(T["A_pad1"].h, 9.0),
    PH,
    ph(1.2, "corner", 0.4, "TOP"),
    "#e6ecf1",
    "soft matt, slightly domed edge",
    dict(colour="#fbea7e", where="whole pad, any colour (RGB); yellow #fbea7e and green #adf77e on the maker's picture"),
    [
        ("TOP", "sixteen pads from above, lit yellow and green"),
        ("ANGLE", "the same at an angle, lights off"),
        ("COVER", "lit"),
        ("VDJ", "from above, lights off"),
    ],
    kind="pad",
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#e6ecf1"),
    bevel=0.8,
    inside=True,
    material="translucent silicone rubber (est)",
    detail=[
        "Milky white when off; the light is brightest in the middle and paler toward the edge.",
        "It stands in the pad module: 8.1 mm of its height are inside the module, about 0.9 mm show.",
    ],
    dims=dict(
        rises_above_module=ph(0.9, "angled picture", 0.5, "ANGLE"),
        module_opening_w=est(22.8, "dark gap round the pad", 0.3),
        module_opening_d=est(22.4, "dark gap round the pad", 0.3),
    ),
)
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(
        w=size(T["A_strip"].w, 8.1),
        d=size(T["A_strip"].h, 8.1),
        h=est(0.1, "its face lies level with the module or a trace below", 0.1),
        corner_r=ph(5.87, "both ends are half circles", 0.2, "TOP"),
    ),
    look=dict(type="touch_strip", style="flat"),
    dims=dict(
        edge_line=ph(
            0.5,
            "bright line along the player's side and dark line at the rear: the strip lies a little deeper than the module",
            0.2,
            "TOP",
        )
    ),
    material="printed film (est)",
    colour="#717479",
    finish="matt grey",
    detail=["Plain grey field without marks; names and arrows are printed above and below it."],
    refs=[("TOP", "both strips from above"), ("ANGLE", "both strips at an angle"), ("VDJ", "from above, lights off")],
    build=["Flat field with half-round ends, 0.1 to 0.3 mm deep in the module."],
    unknown=["exact depth", "position LEDs: none are seen"],
)


# ---- knobs on the top ---------------------------------------------------------------------------------------------------------
def turned(rz):
    return [[round(r, 2), round(z, 2)] for r, z in rz]


ENC = turned([[0, 0], [7.8, 0], [7.45, 13.7], [7.0, 14.6], [6.35, 15.1], [0, 15.1]])
P.part(
    "knob_encoder",
    "Knurled encoder knob (PAD FX, SCROLL)",
    "encoder",
    dict(
        dia=ph(15.6, "width at its foot", 0.3),
        h=ph(15.1, "top above the faceplate", 0.3),
        top_dia=ph(12.7, "flat top inside the rounded edge", 0.4, "TOP"),
        ring_dia=ph(18.1, "translucent ring round its foot", 0.2, "TOP"),
    ),
    look=dict(
        type="encoder", style="encoder_large fluted lit_ring", cap_color="#1b1b1d", body_color="#141416", ribs=66, light="#e8203a"
    ),
    dims=dict(
        flute_count=est(66, "counted on a part of the edge, front and rear picture", 8),
        flute_depth=est(0.25, "fine knurl", 0.15),
        top_edge=ph(1.1, "rounded top edge", 0.4),
        opening_dia=ph(18.1, "seat ring", 0.2, "TOP"),
    ),
    profile=dict(kind="revolve", rz=ENC, base="top face", c="photo", src="FRONT+REAR", tol=0.3),
    material="plastic, soft-touch look",
    colour="#161618",
    finish="matt black, fine straight knurl on the side, plain slightly dished top",
    detail=["No pointer line.", "Turns without end and can be pressed (printed: arrow = turn, sign with a small arrow = press)."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel", 0.3)),
    refs=[("TOP", "three knobs from above"), ("ANGLE", "side of all three"), ("REAR", "side outline over the rim")],
    build=["Revolve the outline.", "Cut the fine knurl.", "Slight dish in the top."],
    unknown=["exact number of flutes", "detents per turn"],
)
P.part(
    "encoder_ring",
    "Light ring under an encoder",
    "led",
    dict(dia=ph(18.1, "outer edge, mean of three", 0.2, "TOP"), h=est(0.8, "low ring round the foot of the knob", 0.4)),
    look=dict(type="led_ring"),
    dims=dict(inner_dia=est(15.9, "just wider than the knob", 0.3)),
    profile=dict(
        rz=turned([[7.95, 0], [9.05, 0], [9.05, 0.6], [8.85, 0.8], [7.95, 0.8], [7.95, 0]]),
        base="top face",
        c="est",
        src="ANGLE",
        tol=0.4,
    ),
    light=dict(colour="#e8203a", where="ring glows red at PAD FX, white at SCROLL"),
    material="translucent plastic",
    colour="#3c3c40",
    finish="smoky grey when off",
    refs=[
        ("TOP", "bright edge round three knobs"),
        ("COVER", "ring lit red at PAD FX and white at SCROLL"),
        ("ANGLE", "ring unlit"),
    ],
    build=["Low ring round the foot of the knob, its light comes from below."],
    unknown=["exact height"],
)
DEP = turned([[0, 0], [7.6, 0], [7.35, 6], [7.25, 12.6], [6.9, 13.2], [6.4, 13.4], [0, 13.4]])
line = lambda z, y0, y1, w, h, colour: dict(box=[w, round(y1 - y0, 2), h], at=[0, round((y0 + y1) / 2, 2), z], colour=colour)
P.part(
    "knob_depth",
    "DEPTH knob",
    "knob",
    dict(
        dia=ph(15.2, "width at its foot", 0.3),
        h=ph(13.4, "top above the faceplate", 0.3),
        top_dia=ph(12.8, "flat top", 0.4, "TOP"),
    ),
    look=dict(type="knob", style="pointer fluted", cap_color="#1b1b1d", body_color="#141416", ribs=60, pointer_color="#e0303c"),
    dims=dict(
        seat_dia=ph(17.47, "dark round seat under the knob", 0.2, "TOP"),
        opening_dia=ph(17.47, "seat", 0.2, "TOP"),
        line_w=ph(0.8, "red line", 0.2, "TOP"),
        line_len_top=ph(3.7, "red line on the top", 0.3, "TOP"),
        line_len_side=ph(7.0, "red line down the side", 1.0, "REAR"),
        flute_count=est(60, "fine knurl as on the encoder", 10),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=DEP),
            line(13.36, -6.5, -2.8, 0.8, 0.08, "#e0303c"),
            dict(box=[0.8, 0.08, 7.0], at=[0, -7.3, 6.3], colour="#e0303c"),
        ],
        base="top face",
        c="photo",
        src="FRONT+REAR",
        tol=0.3,
    ),
    material="plastic",
    colour="#161618",
    finish="matt black, fine straight knurl, red line on the top and down the rear side",
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "ring and disc printed at the usual end stops", 10)),
    refs=[("TOP", "both knobs from above"), ("ANGLE", "side and red line"), ("REAR", "outline over the rim")],
    build=["Revolve the outline.", "Cut the fine knurl.", "Inlay the red line."],
    unknown=["exact number of flutes"],
)
FXS = turned([[0, 0], [6.5, 0], [6.35, 6], [6.25, 12.2], [5.9, 12.8], [5.4, 13.0], [0, 13.0]])
P.part(
    "knob_fxsel",
    "FX SELECT knob",
    "knob",
    dict(
        dia=ph(13.0, "width at its foot", 0.3),
        h=ph(13.0, "top above the faceplate", 0.4),
        top_dia=ph(10.8, "flat top", 0.4, "TOP"),
    ),
    look=dict(type="knob", style="pointer fluted", cap_color="#1b1b1d", body_color="#141416", ribs=50),
    dims=dict(
        seat_dia=ph(15.22, "dark round seat under the knob", 0.2, "TOP"),
        opening_dia=ph(15.22, "seat", 0.2, "TOP"),
        line_w=ph(0.8, "dark line", 0.2, "TOP"),
        line_len_top=ph(4.0, "dark line on the top", 0.4, "TOP"),
        flute_count=est(50, "fine knurl as on the encoder", 10),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=FXS), line(12.96, -5.4, -1.4, 0.8, 0.08, "#050506")],
        base="top face",
        c="photo",
        src="FRONT+REAR+ANGLE",
        tol=0.4,
    ),
    material="plastic",
    colour="#161618",
    finish="matt black, fine straight knurl, a dark cut line as pointer",
    detail=["Steps through the effects; its second name is BEATS / P2."],
    motion=dict(kind="rotate", axis="z", range_deg=est(360, "used to step through a list, so it may turn without end", 60)),
    refs=[("TOP", "both knobs from above"), ("ANGLE", "side")],
    build=["Revolve the outline.", "Cut the fine knurl.", "Cut the pointer line."],
    unknown=["exact number of flutes", "whether it has end stops"],
)
EQB = turned(
    [
        [0, 3.0],
        [6.65, 3.0],
        [6.6, 3.6],
        [6.1, 5.4],
        [5.8, 7.6],
        [5.5, 11.7],
        [5.3, 15.7],
        [5.15, 17.4],
        [4.6, 18.4],
        [3.6, 18.8],
        [0, 18.8],
    ]
)
DECA = lambda r, h: dict(
    xy=[[round(r * math.sin(math.radians(36 * i)), 3), round(-r * math.cos(math.radians(36 * i)), 3)] for i in range(10)], h=h
)


def tall(body, ring):
    return [
        dict(rz=turned([[0, 0], [6.85, 0], [6.8, 2.3], [6.65, 3.0], [0, 3.0]]), colour=ring),
        dict(rz=EQB, within=DECA(6.75, 6.2)),
        dict(rz=EQB, within=dict(DECA(5.75, 20))),
        dict(xy=[[-0.55, -5.75], [0.55, -5.75], [1.0, 1.3], [-1.0, 1.3]], h=0.4, at=[0, 0, 18.65], colour="#f4f4f2"),
        dict(
            pts=[
                [-6.55, 3.4],
                [-5.95, 5.6],
                [-5.55, 11.7],
                [-5.35, 15.7],
                [-5.0, 17.9],
                [-4.4, 19.05],
                [-4.0, 19.05],
                [-4.0, 3.4],
            ],
            d=1.1,
            turn=90,
            colour="#f4f4f2",
        ),
    ]


def tall_knob(id, name, colour, refs, detail):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=ph(13.7, "base ring", 0.2),
            h=ph(18.8, "flat top above the faceplate; the pointer stands 0.3 to 0.4 mm higher", 0.3),
            top_dia=ph(9.6, "flat top", 0.4, "TOP"),
        ),
        look=dict(type="knob", style="pointer ring faceted", cap_color=colour, body_color=colour, skirt_dia=13.7),
        dims=dict(
            ring_dia=ph(13.7, "light ring at the foot", 0.2),
            ring_h=ph(3.0, "light ring at the foot", 0.3),
            ring_top_dia=ph(13.3, "light ring, upper edge", 0.2),
            body_dia_low=ph(11.6, "body 7.6 mm above the faceplate", 0.3),
            body_dia_mid=ph(11.0, "body at 11.7 mm", 0.3),
            body_dia_high=ph(10.6, "body at 15.7 mm", 0.3),
            facet_count=photo(10, "TOP", "corners 36 degrees apart, one under the pointer; read on both TRIM knobs", 0),
            pointer_w_outer=ph(1.2, "pointer at the edge", 0.2, "TOP"),
            pointer_w_inner=ph(2.0, "pointer at its inner end", 0.2, "TOP"),
            pointer_len_top=ph(7.0, "pointer on the top face", 0.4, "TOP"),
            pointer_rise=ph(0.4, "white rib above the cap", 0.2, "FRONT+REAR"),
            seat_dia=ph(14.94, "dark round seat", 0.2, "TOP"),
            opening_dia=ph(14.94, "seat", 0.2, "TOP"),
        ),
        profile=dict(kind="solids", solids=tall(colour, "#c9cbcc"), base="top face", c="photo", src=FIT, tol=0.3),
        material="plastic",
        colour=colour,
        finish="satin, white raised pointer over the top and down the rear side",
        detail=detail,
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "ring and disc printed at the usual end stops", 10)),
        refs=refs,
        build=[
            "Revolve the light ring and the body.",
            "Cut ten flat faces round the body, a corner under the pointer; they fade out below the top edge.",
            "Add the white pointer rib, wider toward the middle.",
        ],
        unknown=["shaft"],
    )


tall_knob(
    "knob_eq",
    "HIGH, MID, LOW and MASTER knob",
    "#2a2a2c",
    [
        ("TOP", "seven knobs from above"),
        ("ANGLE", "side with the light ring"),
        ("REAR", "outline over the rim"),
        ("FRONT", "outline over the rim"),
    ],
    ["Black body that flares toward its foot, on a light grey ring 3 mm high."],
)
tall_knob(
    "knob_trim",
    "TRIM knob",
    "#a9acac",
    [("TOP", "both knobs from above"), ("ANGLE", "side"), ("REAR", "outline over the rim")],
    ["The same shape as the black knobs, all in light grey."],
)

# ---- faders -------------------------------------------------------------------------------------------------------------------
CW, CD, CH0, CH1 = 20.2, 10.5, 2.1, 14.2
GRO = [[0.6, CH1], [0.6, 13.3], [-0.6, 13.3], [-0.6, CH1]]
P.part(
    "fader_cap",
    "Fader cap (both channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(CW, "long side at its foot", 0.25),
            d=ph(CD, "short side at its foot", 0.25),
            h=ph(CH1, "top above the faceplate", 0.3),
            color="#9fa4a8",
            finish="metal",
            line=False,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=ph(CH0, "gap under the cap", 0.3),
        top_w=ph(19.5, "long side at the top", 0.2, "TOP"),
        top_d=ph(8.05, "short side at the top", 0.2, "TOP"),
        groove_w=ph(1.2, "groove across the top and down both ends", 0.2, "TOP"),
        groove_depth=est(0.9, "dark line, its floor is not visible", 0.4),
        corner_bevel=ph(0.9, "bevelled upright corners", 0.3, "ANGLE"),
        stem_w=est(4.0, "black stem seen under the cap", 1.0),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-10.1, CH0], [10.1, CH0], [9.95, 12.8], [9.75, CH1], [-9.75, CH1], [-9.95, 12.8]],
        narrow=[[-5.25, CH0], [5.25, CH0], [4.75, 8.6], [4.25, 13.4], [4.02, CH1]]
        + GRO
        + [[-4.02, CH1], [-4.25, 13.4], [-4.75, 8.6]],
        c="photo",
        src=FIT,
        tol=0.3,
        base="top face",
    ),
    material="plastic with a metal-look coat (est)",
    colour="#9fa4a8",
    finish="satin silver, bright bevelled edges",
    detail=[
        "A wedge with slightly convex long faces.",
        "One groove runs across the middle of the top and down both ends and splits the top into two bars.",
        "The crossfader has the same cap turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=ph(45.1, "outer lines of the printed scale", 0.5, "TOP")),
    refs=[
        ("TOP", "three caps from above"),
        ("ANGLE", "long and short side"),
        ("FRONT", "outline over the rim"),
        ("COVER", "all three"),
    ],
    build=[
        "Body that both outlines share.",
        "Bevel the edges 0.5 to 0.9 mm.",
        "Groove across the top and the ends.",
        "Black stem below.",
    ],
    unknown=["stem size"],
)
TS = [
    [-8.5, 1.65],
    [8.5, 1.65],
    [8.5, 3.0],
    [7.2, 4.6],
    [5.6, 7.4],
    [4.4, 10.4],
    [3.4, 11.6],
    [3.4, 12.2],
    [0.35, 12.2],
    [0.35, 11.5],
    [-0.35, 11.5],
    [-0.35, 12.2],
    [-3.4, 12.2],
    [-3.4, 11.6],
    [-4.4, 10.4],
    [-5.6, 7.4],
    [-7.2, 4.6],
    [-8.5, 3.0],
]
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(16.8, "width at its foot", 0.3),
            d=ph(17.0, "depth at its foot", 0.3),
            h=ph(12.2, "ridge above the faceplate", 0.3),
            color="#a6abaf",
            finish="metal",
            line=False,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=ph(1.65, "gap under the cap", 0.3),
        ridge_w=ph(16.5, "ridge from end to end", 0.2, "TOP"),
        ridge_d=ph(6.8, "ridge front to rear", 0.2, "TOP"),
        groove_w=ph(0.7, "dark groove in the middle of the ridge", 0.2, "TOP"),
        lip_h=est(1.4, "upright front and rear lip, seen at an angle", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=TS, d=16.8, turn=90, within=dict(inset=[[0, 0], [0, 1.65], [0.15, 12.2]], w=16.8, d=30, r=0.3), round=0.25)
        ],
        base="top face",
        c="photo",
        src=FIT + "+ANGLE",
        tol=0.5,
    ),
    material="plastic with a metal-look coat (est)",
    colour="#a6abaf",
    finish="satin silver",
    detail=[
        "Saddle shape: a high ridge in the middle, hollow ramps to the front and to the rear.",
        "A dark groove runs along the middle of the ridge.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=ph(60.3, "eleven lines of the printed scale", 0.5, "TOP")),
    refs=[
        ("TOP", "both caps from above"),
        ("ANGLE", "front ramp and ridge"),
        ("FRONT", "outline over the rim"),
        ("REAR", "outline over the rim"),
    ],
    build=["Pull the saddle outline across the width.", "Groove along the ridge.", "Round the edges 0.25 mm."],
    unknown=["exact curve of the ramps"],
)
P.part(
    "meter_lens",
    "Level meter window",
    "lens",
    dict(
        w=T["meter"].w,
        d=T["meter"].h,
        h=est(0.4, "it lies level with the faceplate, a fine edge line shows", 0.3),
        corner_r=ph(1.5, "corner", 0.5, "TOP"),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        led_w=T["mL1"].w,
        led_d=T["mL1"].h,
        led_pitch=ph(6.41, "mean of 24 lit bars", 0.03, "TOP"),
        column_gap=ph(8.03, "between the two columns", 0.1, "TOP"),
        leds_below_window_top=est(0.3, "printed windows behind the lens", 0.2),
        opening_w=est(19.8, "seat of the window", 0.3),
        opening_d=est(88.9, "seat of the window", 0.3),
    ),
    light=dict(colour="red, red, amber, then nine green from the rear", count=24),
    material="smoked acrylic",
    colour="#0c0c0d",
    finish="gloss; with the lights off the bars show as light grey dashes on dark grey",
    refs=[("TOP", "window with all bars lit"), ("ANGLE", "window with the lights off"), ("VDJ", "from above"), ("COVER", "lit")],
    build=["Rounded slab level with the faceplate.", "Two columns of twelve bars behind it."],
)
SWS = [
    dict(box=[5.2, 11.4, 0.3], at=[0, 0, -1.6], colour="#060607"),
    dict(box=[5.05, 6.7, 3.0], at=[0, -2.4, -1.3], r=0.2, bevel=0.2),
] + [dict(box=[4.4, 0.35, 0.5], at=[0, round(-5.0 + 0.88 * i, 2), 1.7]) for i in range(7)]
P.part(
    "source_switch",
    "PC / MIXER slide switch",
    "switch",
    dict(w=T["A_src"].w, d=T["A_src"].h, h=ph(2.2, "top of the slider above the faceplate", 0.4, "FRONT+REAR")),
    look=dict(type="switch", style="slide"),
    dims=dict(
        opening_w=T["A_src"].w,
        opening_d=T["A_src"].h,
        slider_w=ph(5.05, "ribbed slider", 0.2, "TOP"),
        slider_d=ph(6.7, "ribbed slider", 0.3, "TOP"),
        travel=ph(4.8, "from its place at A (rear) to its place at B (front)", 0.5, "TOP"),
        rib_count=ph(7, "light lines across the slider", 1, "TOP"),
    ),
    profile=dict(kind="solids", solids=SWS, base="top face", c="photo", src="TOP+FRONT", tol=0.4),
    material="plastic",
    colour="#121213",
    finish="black, ribbed across",
    detail=[
        "A black slider with seven cross ribs in a black slot.",
        "On the maker's picture A stands at PC (rear), B at MIXER (front).",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=ph(4.8, "two positions", 0.5, "TOP"), positions=2),
    refs=[("TOP", "both switches from above"), ("ANGLE", "both switches at an angle")],
    build=["Slot in the faceplate.", "Ribbed slider, at the rear end for A, at the front end for B (turned by 180 degrees)."],
)
P.part(
    "led_dot",
    "Round LED",
    "led",
    dict(dia=T["led_A"].dia, h=est(0.6, "low dome just above the faceplate", 0.4)),
    look=dict(type="led", style="round"),
    dims=dict(opening_dia=T["led_A"].dia),
    light=dict(colour="#e0262e", where="whole lens"),
    profile=dict(
        rz=turned([[0, -1.5], [1.33, -1.5], [1.33, 0], [1.05, 0.4], [0.55, 0.57], [0, 0.6]]),
        base="top face",
        c="est",
        src="TOP",
        tol=0.4,
    ),
    material="red plastic lens",
    colour="#805153",
    finish="dull rose when off, clear lens",
    standard="led_3mm",
    refs=[("TOP", "three LEDs from above"), ("ANGLE", "the same at an angle"), ("COVER", "one lit red")],
    build=["Small dome in a round hole."],
)

# ---- jog wheel ----------------------------------------------------------------------------------------------------------------
JX = {"A": 78.2, "B": 348.8}
JY = 190.1
P.part(
    "jog_base",
    "Jog wheel, black base ring",
    "jog",
    dict(dia=ph(119.8, "at the faceplate", 0.5, "FRONT+REAR"), h=ph(1.98, "up to the acrylic ring", 0.3, "FRONT")),
    look=dict(type="jog_part"),
    dims=dict(
        top_dia=ph(118.0, "at its upper edge", 0.5, "FRONT"),
        opening_dia=est(116.0, "the hole in the faceplate must be smaller than this ring, which covers its edge", 4),
    ),
    profile=dict(
        rz=turned([[45, 0], [59.9, 0], [59.0, 1.98], [45, 1.98], [45, 0]]), base="top face", c="photo", src="FRONT+REAR", tol=0.4
    ),
    material="plastic (est)",
    colour="#111113",
    finish="matt black",
    detail=["It stays still while the wheel turns (est).", "Seen as a dark step in the shade under the acrylic ring."],
    refs=[("FRONT", "dark step under the ring"), ("ANGLE", "dark step under the ring")],
    build=["Low ring under the wheel."],
    unknown=["what lies inside", "hole in the faceplate"],
)
P.part(
    "jog_ring",
    "Jog wheel, clear acrylic ring",
    "jog",
    dict(
        dia=ph(136.2, "mean of the top, front and rear picture", 0.4),
        h=ph(8.53, "upper edge above the faceplate", 0.25),
        top_dia=ph(134.6, "inside the upper chamfer", 0.4, "FRONT"),
        hub_dia=ph(62.6, "middle plate", 0.3, "TOP"),
    ),
    look=dict(
        type="jog_wheel",
        style="flat touch plate, clear rim",
        top_color="#29292b",
        rim_color="#5a6573",
        hub_color="#232325",
        ring_count=14,
        edge="plain",
        top_surface="vinyl-style grooved disc",
        touch="capacitive",
        light_ring="needle position",
        light="#fdc047",
    ),
    dims=dict(
        z_bottom=ph(1.98, "lower edge above the faceplate", 0.25, "FRONT"),
        chamfer=ph(0.8, "upper edge", 0.2, "FRONT"),
        inner_dia=est(116.0, "it goes on under the black plate; one screw shows through it at r 63", 6),
        first_turn_deg=ph(-1.2, "both wheels are turned by this much on the maker's picture", 0.3, "TOP"),
    ),
    profile=dict(
        rz=turned([[58, 1.98], [67.7, 1.98], [68.1, 2.4], [68.1, 7.73], [67.3, 8.53], [58, 8.53], [58, 1.98]]),
        base="top face",
        c="photo",
        src=FIT,
        tol=0.25,
    ),
    material="clear acrylic",
    colour="#5a6573",
    finish="polished, smoky blue-grey, shows bright lines along its edges",
    detail=[
        "A clear ring 6.5 mm thick round the wheel: you see the dark plate behind it and bright lines where light runs along its edges.",
        "Smooth, without finger scoops.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the black plate senses the hand"),
    refs=[
        ("TOP", "ring from above"),
        ("ANGLE", "ring at an angle, clear edge"),
        ("FRONT", "outline over the rim"),
        ("COVER", "both wheels"),
    ],
    build=["Clear ring with a 0.8 mm chamfer.", "Place it over the black base ring."],
    unknown=["inner edge under the plate"],
)
GR = [40.1 + 1.615 * i for i in range(14)]
gro = [q for r in reversed(GR) for q in ([r + 0.3, 1.2], [r, 0.95], [r - 0.3, 1.2])]
P.part(
    "jog_plate",
    "Jog wheel, grooved black plate",
    "jog",
    dict(
        dia=ph(124.1, "outer edge", 0.3, "TOP"),
        h=ph(1.2, "from the acrylic ring (8.5) to its face (9.7 above the faceplate)", 0.3, "FRONT+REAR"),
    ),
    look=dict(type="jog_part"),
    dims=dict(
        inner_dia=ph(77.4, "window of the light ring", 0.3, "TOP"),
        groove_count=ph(14, "counted from above", 0, "TOP"),
        groove_pitch=ph(1.615, "mean of 13 steps", 0.03, "TOP"),
        first_groove_r=ph(40.1, "innermost groove", 0.2, "TOP"),
        last_groove_r=ph(61.1, "outermost groove", 0.2, "TOP"),
        groove_depth=est(0.25, "fine turned groove", 0.15),
        groove_w=est(0.6, "dark and light line together", 0.2),
    ),
    profile=dict(
        rz=turned([[38.7, 0], [62.05, 0], [62.05, 0.9], [61.75, 1.2]] + gro + [[38.7, 1.2], [38.7, 0]]),
        base="upper face of the acrylic ring",
        c="photo",
        src="TOP+FRONT",
        tol=0.3,
    ),
    material="plastic or metal, painted (est)",
    colour="#29292b",
    finish="matt black, 14 turned grooves",
    detail=[
        "Fourteen fine round grooves 1.6 mm apart, like the grooves of a record.",
        "Held by five small screws on a circle of r 57.7.",
    ],
    refs=[("TOP", "plate from above"), ("ANGLE", "plate at an angle"), ("COVER", "both plates")],
    build=["Turn the ring with its grooves.", "Five screws."],
)
SEAM = lambda a: dict(
    box=[0.3, 7.6, 0.06],
    at=[round(35.0 * math.sin(math.radians(a)), 2), round(-35.0 * math.cos(math.radians(a)), 2), 1.1],
    turn=a,
    colour="#1b1b1c",
)
P.part(
    "jog_window",
    "Jog wheel, light ring window",
    "lens",
    dict(dia=ph(77.4, "outer edge", 0.3, "TOP"), h=est(1.1, "a trace below the black plate", 0.3)),
    look=dict(type="led_ring"),
    dims=dict(
        inner_dia=ph(62.6, "inner edge", 0.3, "TOP"),
        seam_count=ph(3, "fine upright seams 120 degrees apart, at 30, 150 and 270 degrees", 0, "TOP"),
        lit_len=ph(5.1, "lit field across the ring", 0.4, "TOP"),
        lit_w=ph(2.0, "lit field along the ring", 0.4, "TOP"),
        lit_r=ph(35.2, "middle of the lit field", 0.4, "TOP"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=turned([[31.3, 0], [38.7, 0], [38.7, 1.1], [31.3, 1.1], [31.3, 0]]))] + [SEAM(a) for a in (30, 150, 270)],
        base="upper face of the acrylic ring",
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    light=dict(
        colour="#fdc047",
        where="one short field shows the playing position and moves round; the maker's picture has it at 318 degrees",
    ),
    material="translucent grey plastic, three pieces",
    colour="#6e6f72",
    finish="matt grey, clear when lit",
    refs=[("TOP", "ring with one lit field"), ("COVER", "a longer orange field lit"), ("ANGLE", "ring unlit with its seams")],
    build=["Flat ring let into the plate, split by three seams.", "One amber field in it."],
    unknown=["number of LEDs"],
)
P.part(
    "jog_centre",
    "Jog wheel, middle plate",
    "jog",
    dict(dia=ph(62.6, "outer edge", 0.3, "TOP"), h=ph(1.2, "level with the grooved plate", 0.4, "FRONT")),
    look=dict(type="jog_part"),
    dims=dict(inner_dia=ph(38.0, "hole for the dial", 0.3, "TOP"), print_r=ph(22.0, "foot of the printed letters", 0.4, "TOP")),
    profile=dict(
        rz=turned([[19.0, 0], [31.3, 0], [31.3, 1.0], [31.1, 1.2], [19.0, 1.2], [19.0, 0]]),
        base="upper face of the acrylic ring",
        c="photo",
        src="TOP",
        tol=0.3,
    ),
    material="plastic (est)",
    colour="#262628",
    finish="matt black, very dark grey print that hardly shows",
    detail=["The words round the dial are only a little lighter than the plate."],
    refs=[("TOP", "plate and print from above"), ("ANGLE", "plate at an angle")],
    build=["Flat ring.", "Print on a circle.", "Three larger screws at r 22.95."],
)


def dial():
    out = [dict(rz=turned([[0, 0], [18.45, 0], [18.45, 1.6], [18.1, 2.0], [0, 2.0]]))]
    for a in (60, 180, 300):  # hollow between the rim (r 16.15) and an inner bow
        arc = [[16.15 * math.sin(math.radians(a + b)), -16.15 * math.cos(math.radians(a + b))] for b in range(-52, 53, 8)]
        mx, my = 22.4 * math.sin(math.radians(a)), -22.4 * math.cos(math.radians(a))
        bow = [
            [mx + 16.0 * math.sin(math.radians(a + 180 + b)), my - 16.0 * math.cos(math.radians(a + 180 + b))]
            for b in range(-47, 48, 8)
        ]
        out.append(dict(xy=[[round(x, 2), round(y, 2)] for x, y in arc + bow], h=3, at=[0, 0, 0.9], cut=True))
    return out


P.part(
    "jog_dial",
    "Jog wheel, torque dial",
    "jog",
    dict(
        dia=ph(36.9, "outer edge", 0.3, "TOP"),
        h=ph(2.0, "from the acrylic ring to its face, about 10.5 above the faceplate", 0.5, "FRONT+REAR"),
    ),
    look=dict(type="jog_part"),
    dims=dict(
        gap=ph(0.55, "dark gap round it", 0.2, "TOP"),
        scoop_count=ph(3, "hollows at 60, 180 and 300 degrees", 0, "TOP"),
        scoop_outer_r=ph(16.15, "outer edge of a hollow", 0.4, "TOP"),
        scoop_inner_r=ph(6.4, "nearest point of the inner bow", 0.5, "TOP"),
        scoop_depth=est(1.1, "the shade inside suggests a shallow hollow", 0.8),
    ),
    profile=dict(kind="solids", solids=dial(), base="upper face of the acrylic ring", c="photo", src="TOP", tol=0.5),
    material="plastic (est)",
    colour="#2f2f31",
    finish="matt black, hollows darker with soft floors",
    detail=[
        "A round dial with three bow-shaped hollows for the fingers; between them stands a three-pointed web.",
        "Turning it to LOOSEN or TIGHTEN changes how hard the wheel turns.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("TOP", "dial from above"), ("ANGLE", "dial at an angle"), ("COVER", "both dials")],
    build=["Low cylinder.", "Cut three bow-shaped hollows with a sloping floor."],
    unknown=["depth of the hollows"],
)
screw(
    "jog_screw_small",
    "Jog wheel, small screw",
    photo(4.39, "TOP", "mean of 10 screws", 0.15),
    HEAD(0.7, 0.4),
    2.4,
    "#4a4a4c",
    "dark metal, satin",
    [("TOP", "five on each wheel"), ("ANGLE", "five on each wheel")],
    ["Cross recess (Phillips); its head lies almost level in the plate."],
    "TOP",
)
screw(
    "jog_screw_large",
    "Jog wheel, large screw",
    photo(5.84, "TOP", "mean of 6 screws", 0.15),
    HEAD(1.2, 0.5),
    3.4,
    "#58585a",
    "dark metal, satin",
    [("TOP", "three round each dial"), ("ANGLE", "three round each dial")],
    ["Cross recess (Phillips)."],
    "TOP",
)

# ---- front and rear wall ----------------------------------------------------------------------------------------------------------
PK = turned([[0, 0], [4.9, 0], [4.85, 2], [4.4, 5], [3.95, 11], [3.75, 14.3], [3.4, 15.6], [2.4, 16.2], [0, 16.3]])
P.part(
    "panel_knob",
    "Small knob on the front and rear wall",
    "knob",
    dict(
        dia=ph(9.8, "width at its foot", 0.3, "TOP+FRONT+REAR"),
        protrude=ph(17.1, "tip from the black wall panel", 0.8, "TOP"),
        top_dia=ph(7.5, "near its tip", 0.3, "TOP"),
    ),
    look=dict(type="knob", style="pointer smooth", cap_color="#1a1a1b", body_color="#151516"),
    dims=dict(
        rib_w=ph(1.1, "raised pointer rib", 0.3, "REAR"),
        rib_len=ph(5.0, "pointer rib from the middle of the tip to its edge", 0.6, "REAR"),
        out_of_case=ph(12.0, "tip from the outer face of the case", 0.6, "TOP"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=PK),
            dict(box=[1.1, 4.6, 0.8], at=[0, -2.3, 15.6], r=0.3),
            dict(box=[1.1, 0.8, 14.5], at=[0, -4.0, 1.5], r=0.2),
        ],
        base="black wall panel",
        c="photo",
        src="TOP+FRONT+REAR",
        tol=0.5,
    ),
    material="soft plastic (est)",
    colour="#171718",
    finish="matt black, black pointer rib on the tip and along the side; no white mark",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual pot", 10)),
    refs=[
        ("ANGLE", "two front knobs with nut and washer"),
        ("REAR", "five rear knobs from the tip"),
        ("TOP", "outline of all seven beyond the case"),
        ("FRONT", "two front knobs from the tip"),
    ],
    build=["Revolve the outline.", "Add the pointer rib over the tip and down the side."],
    unknown=["shaft"],
)
hexa = lambda r: [
    [round(r * math.cos(math.radians(60 * i + 30)), 2), round(r * math.sin(math.radians(60 * i + 30)), 2)] for i in range(6)
]
P.part(
    "pot_nut",
    "Hexagon nut with washer",
    "screw",
    dict(dia=ph(14.12, "washer, mean of 7", 0.15, "FRONT+REAR"), h=est(2.6, "washer 0.6 and nut 2.0", 0.7)),
    look=dict(type="screw", style="hex_nut"),
    dims=dict(
        nut_across_corners=ph(12.7, "corners of the nut", 0.4, "REAR"),
        nut_across_flats=ph(11.0, "flats of the nut", 0.4, "REAR"),
        washer_h=est(0.6, "usual washer", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[14.12, 0.6], bevel=0.1), dict(xy=hexa(6.35), h=2.0, at=[0, 0, 0.6])],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="nickel-plated steel",
    colour="#b9bcbd",
    finish="bright metal",
    refs=[("REAR", "five nuts at the rear"), ("ANGLE", "two nuts at the front"), ("FRONT", "two nuts at the front")],
    build=["Flat washer.", "Hexagon nut on it, each turned to another angle."],
)
P.part(
    "trimmer",
    "Small trimmer knob",
    "knob",
    dict(
        dia=ph(5.3, "cap", 0.4, "FRONT"),
        protrude=ph(7.5, "tip from the black wall panel", 1.5, "ANGLE"),
        top_dia=ph(4.6, "tip", 0.5, "ANGLE"),
    ),
    look=dict(type="knob", style="pointer", cap_color="#19191a", body_color="#0f0f10"),
    dims=dict(
        opening_dia=ph(6.91, "hole in the wall panel", 0.2, "FRONT"), collar_dia=ph(6.6, "wide foot in the hole", 0.5, "ANGLE")
    ),
    profile=dict(
        rz=turned([[0, -2], [3.3, -2], [3.3, 0.8], [2.6, 2.6], [2.65, 5.8], [2.45, 7.2], [2.1, 7.5], [0, 7.5]]),
        base="black wall panel",
        c="photo",
        src="ANGLE+FRONT",
        tol=1.0,
    ),
    material="plastic",
    colour="#121213",
    finish="black, satin, a fine pointer line on the tip",
    detail=["A bell-shaped foot fills the hole, a slim cap stands on it."],
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual trimmer", 20)),
    refs=[("ANGLE", "four trimmers at an angle"), ("FRONT", "four trimmers from the tip"), ("DFRONT", "smaller copy")],
    build=["Revolve the outline.", "Fine line on the tip."],
)
P.part(
    "phones_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=ph(5.58, "bright ring", 0.2, "FRONT"), protrude=est(0.8, "ring stands a little out of its black seat", 0.6)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(
        hole_dia=F["j35_hole"].dia,
        seat_dia=ph(8.0, "black seat round it", 0.4, "FRONT"),
        opening_dia=ph(8.0, "seat", 0.4, "FRONT"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[2.79, 0], [4.0, 0], [4.0, 0.5], [3.7, 0.8], [2.79, 0.8], [2.79, 0]]), colour="#0c0c0d"),
            dict(rz=turned([[1.8, -3], [2.79, -3], [2.79, 0.8], [1.8, 0.8], [1.8, -3]]), colour="#b4b6b8", metal=True),
        ],
        base="black wall panel",
        c="photo",
        src="FRONT",
        tol=0.4,
    ),
    material="nickel ring in a black plastic seat",
    colour="#b4b6b8",
    finish="bright ring",
    standard="jack-3.5-panel",
    refs=[("FRONT", "ring and hole"), ("ANGLE", "at an angle")],
    build=["Black round seat.", "Bright ring with a 3.6 mm hole."],
)
P.part(
    "jack_635",
    "6.35 mm jack with nut",
    "socket",
    dict(dia=ph(13.6, "washer", 0.5, "FRONT+REAR"), protrude=ph(6.0, "threaded bush beyond the wall panel", 1.0, "ANGLE")),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        hole_dia=F["j63_hole"].dia,
        nut_across_corners=ph(12.6, "corners of the nut", 0.5, "FRONT"),
        bush_dia=ph(9.2, "threaded bush", 0.4, "FRONT"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[13.6, 0.6], bevel=0.1),
            dict(xy=hexa(6.3), h=2.0, at=[0, 0, 0.6]),
            dict(rz=turned([[3.25, 0], [4.6, 0], [4.6, 5.6], [4.2, 6.0], [3.25, 6.0], [3.25, 0]])),
            dict(cyl=[6.45, 0.4], at=[0, 0, 0], colour="#050505"),
        ],
        base="black wall panel",
        c="photo",
        src="FRONT+ANGLE",
        tol=0.8,
    ),
    material="nickel-plated metal",
    colour="#b9bcbd",
    finish="bright metal, dark bore",
    standard="jack-6.35-panel",
    refs=[("ANGLE", "headphone jack at an angle"), ("FRONT", "headphone jack"), ("REAR", "MIC 2 jack")],
    build=["Washer, hexagon nut, threaded bush with a 6.35 mm bore."],
    unknown=["thread pitch"],
)
XB = "#1b1b20"
P.part(
    "xlr_female",
    "XLR socket, female (MIC 1)",
    "socket",
    dict(dia=R["micx_flange"].dia, protrude=est(2.7, "shared part xlr_female_pcb_neutrik_a, collar", 0.5)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        insert_dia=R["micx_insert"].dia,
        pin_hole_dia=R["micx_h1"].dia,
        pin_spacing=ph(8.2, "between the two upper holes", 0.15, "REAR"),
        third_pin_below=ph(4.0, "lower hole under the line of the upper two", 0.2, "REAR"),
        screw_offset=ph(10.1, "both screws stand this far to the side and up or down of the middle", 0.3, "REAR"),
        bore_dia=ph(18.6, "round opening in which the insert stands", 0.5, "REAR"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[9.3, -8], [11.9, -8], [11.9, 2.1], [11.4, 2.7], [9.9, 2.7], [9.3, 1.8], [9.3, -8]])),
            dict(cyl=[18.7, 0.5], at=[0, 0, -8]),
            dict(rz=turned([[0, -8], [7.35, -8], [7.35, 0.6], [7.0, 0.9], [0, 0.9]]), colour="#2a2a2e"),
            dict(box=[5.6, 3.0, 9.0], at=[0, -8.4, -7.6], colour="#0a0a0b"),
        ]
        + [dict(cyl=[2.95, 6], at=[x, y, -4], cut=True) for x, y in ((-4.1, 0.05), (4.1, 0.05), (0, 4.0))],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour=XB,
    finish="satin black, insert a little lighter with the socket maker's mark (leave it out)",
    standard="xlr_female_pcb_neutrik_a",
    refs=[("REAR", "socket with two screws"), ("DREAR", "smaller copy")],
    detail=[
        "Round collar 23.9 mm wide; it reaches up into the bevel of the frame, which is cut away round it.",
        "A latch opening lies at the top of the bore.",
    ],
    build=[
        "Round collar with a stepped bore.",
        "Insert with three holes.",
        "Two screws, upper left and lower right as you look at the wall.",
    ],
    unknown=["depth of the bore"],
)
P.part(
    "xlr_male",
    "XLR socket, male (MASTER OUT)",
    "socket",
    dict(dia=R["xL_flange"].dia, protrude=est(2.7, "shared part xlr_male_pcb_neutrik_a, collar", 0.5)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=R["xL_bore"].dia,
        pin_dia=ph(2.35, "gold pin", 0.3, "REAR"),
        pin_spacing=ph(8.0, "between the two upper pins", 0.2, "REAR"),
        third_pin_below=ph(4.0, "lower pin under the line of the upper two", 0.2, "REAR"),
        screw_offset=ph(10.0, "both screws stand this far to the side and up or down of the middle", 0.3, "REAR"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[8.63, -12], [11.44, -12], [11.44, 2.1], [11.0, 2.7], [9.1, 2.7], [8.63, 2.2], [8.63, -12]])),
            dict(cyl=[17.3, 0.5], at=[0, 0, -12], colour="#141417"),
        ]
        + [
            dict(cyl=[2.35, 11.5], at=[x, y, -12], bevel=0.6, colour="#d9a94e", metal=True)
            for x, y in ((-4.0, 0.0), (4.0, 0.0), (0, 4.0))
        ],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic, gold-plated pins",
    colour=XB,
    finish="satin black collar, gold pins",
    standard="xlr_male_pcb_neutrik_a",
    refs=[("REAR", "two sockets with two screws each"), ("DREAR", "smaller copy")],
    detail=[
        "Round collar 22.9 mm wide with a wide bore; three gold pins stand in it, the third one below the other two.",
        "Small dark notches at the left, right and bottom of the bore.",
    ],
    build=[
        "Round collar with a deep bore.",
        "Three gold pins with round tips.",
        "Two screws, upper left and lower right as you look at the wall.",
    ],
    unknown=["depth of the bore"],
)


def rca(id, name, colour, what):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(11.04, "black surround, mean of 6", 0.15, "REAR"),
            protrude=est(5.0, "it ends about level with the case; it does not show beyond the rim from above", 1.5),
        ),
        look=dict(type="socket", style=what),
        dims=dict(
            barrel_dia=ph(8.16, "gold barrel, mean of 6", 0.15, "REAR"),
            hole_dia=R["rAR_hole"].dia,
            insert_dia=ph(6.2, "coloured ring", 0.3, "REAR"),
            pitch=ph(14.1, "distance to the other socket of the pair", 0.15, "REAR"),
            opening_dia=ph(11.04, "surround", 0.15, "REAR"),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(rz=turned([[4.1, 0], [5.52, 0], [5.4, 0.7], [4.1, 1.0], [4.1, 0]]), colour="#1a1a1c"),
                dict(
                    rz=turned([[3.2, 0], [4.08, 0], [4.08, 4.4], [3.8, 5.0], [3.2, 5.0], [3.2, 0]]), colour="#cda766", metal=True
                ),
                dict(rz=turned([[1.69, 0], [3.2, 0], [3.2, 4.8], [1.69, 4.8], [1.69, 0]]), colour=colour),
                dict(cyl=[3.4, 0.4], colour="#060606"),
            ],
            base="black wall panel",
            c="photo",
            src="REAR",
            tol=0.8,
        ),
        material="gold-plated barrel, plastic insert, black plastic surround",
        colour=f"{colour} insert, #cda766 barrel",
        finish="bright gold barrel",
        standard="rca-panel-jack",
        refs=[("REAR", "six sockets straight on"), ("DREAR", "smaller copy")],
        build=["Black surround.", "Gold barrel.", "Coloured insert with a 3.4 mm hole."],
        unknown=["how far it stands out of the wall panel"],
    )


rca("rca_red", "RCA socket, red (left channel)", "#b5353b", "rca_red")
rca("rca_white", "RCA socket, white (right channel)", "#dcdcd6", "rca_white")
P.part(
    "phono_key",
    "PHONO / LINE push switch",
    "button",
    dict(
        w=ph(6.7, "mean of two", 0.3, "REAR"),
        d=ph(6.95, "height on the wall, mean of two", 0.3, "REAR"),
        protrude=est(3.0, "it is out at PHONO; how far is not visible", 1.5),
    ),
    look=dict(type="button", style="push_lock", cap_color="#1a1a1c"),
    dims=dict(
        cap_w=ph(5.2, "key inside its black opening", 0.3, "REAR"),
        cap_h=ph(5.2, "key inside its black opening", 0.3, "REAR"),
        dimple_dia=ph(2.6, "round hollow in the key", 0.4, "REAR"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[6.7, 6.95, 0.3], r=0.5, colour="#08080a"),
            dict(box=[5.2, 5.2, 3.0], r=0.5, bevel=0.5),
            dict(ball=3.4, at=[0, 0, 2.55], cut=True),
        ],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#1d1d20",
    finish="satin black with a round hollow",
    motion=dict(kind="press, stays in", axis="y", travel_mm=est(2.0, "usual push switch", 1.0)),
    refs=[("REAR", "two keys beside the PRE-TRIM knobs"), ("DREAR", "smaller copy")],
    build=["Square key with rounded edges in a black opening.", "Shallow round hollow."],
)
P.part(
    "ground_post",
    "Ground post",
    "socket",
    dict(dia=R["gnd"].dia, protrude=ph(11.5, "6.5 beyond the rear face of the case", 1.0, "TOP")),
    look=dict(type="socket", style="ground"),
    dims=dict(screw_dia=R["gnd_in"].dia, out_of_case=ph(6.5, "beyond the rear face of the case, seen from above", 0.6, "TOP")),
    profile=dict(
        rz=turned([[0, 0], [2.4, 0], [2.4, 2.5], [3.9, 2.5], [3.9, 9.6], [3.4, 10.2], [1.4, 10.2], [1.4, 11.5], [0, 11.5]]),
        base="black wall panel",
        c="photo",
        src="TOP+REAR",
        tol=0.8,
    ),
    material="nickel-plated metal",
    colour="#b7b9ba",
    finish="bright metal, straight knurl",
    detail=["Knurled thumb nut on a threaded pin; about 40 teeth."],
    refs=[("REAR", "straight on"), ("TOP", "seen beyond the rear edge"), ("DREAR", "smaller copy")],
    build=["Threaded pin.", "Knurled nut with a small chamfer."],
    unknown=["thread"],
)
P.part(
    "dc_jack",
    "DC socket",
    "socket",
    dict(
        w=ph(9.2, "face of the socket", 0.3, "REAR"),
        hgt=ph(11.1, "face of the socket", 0.3, "REAR"),
        protrude=est(0.3, "its face lies almost level with the wall panel", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=R["dc_hole"].dia,
        pin_dia=est(2.1, "shared part dc_jack_pcb_5_5x2_1; the picture shows a bright pin about this wide", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.2, 11.1, 8.3], at=[0, 0, -8], r=0.5, bevel=0.2),
            dict(cyl=[6.23, 9], at=[0, -0.75, -7.2], cut=True),
            dict(cyl=[2.1, 6.4], at=[0, -0.75, -7.2], bevel=0.5, colour="#c9cbcd", metal=True),
        ],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="black plastic, metal pin",
    colour="#1c1c21",
    finish="satin black",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[("REAR", "socket with its pin"), ("DREAR", "smaller copy")],
    build=["Black block with a 6.2 mm bore.", "Bright pin in it."],
)
P.part(
    "power_switch",
    "POWER slide switch",
    "switch",
    dict(w=R["power"].w, d=R["power"].h, protrude=est(0.8, "small slider in a framed opening", 0.6)),
    look=dict(type="switch", style="slide"),
    dims=dict(frame_w=est(0.45, "light grey line round the opening", 0.15), slider_w=ph(3.4, "black slider", 0.5, "REAR")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[7.87, 5.0, 0.15], r=0.5, colour="#a9a6a4"),
            dict(box=[6.9, 4.1, 0.25], r=0.2, colour="#0b0b0c"),
            dict(box=[3.4, 3.7, 0.9], at=[1.6, 0, 0], r=0.2, colour="#1b1b1d"),
        ],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#1b1b1d",
    finish="satin black in a light grey printed frame",
    detail=[
        "A small black slider in an opening with a light grey frame; OFF is printed on the left, ON on the right as you look at the wall."
    ],
    motion=dict(kind="slide", axis="x", travel_mm=est(2.5, "usual small slide switch", 1.0), positions=2),
    refs=[("REAR", "switch over the words OFF and ON"), ("DREAR", "smaller copy")],
    build=["Framed opening.", "Small slider."],
    unknown=["how far the slider stands out"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=R["usb"].w, hgt=R["usb"].h, protrude=est(0.6, "its metal face stands a trace out of the wall panel", 0.6)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        ear_x0=ph(37.3, "the opening in the wall has a wide middle: left end", 0.3, "REAR"),
        ear_x1=ph(55.5, "right end", 0.3, "REAR"),
        ear_z0=ph(11.2, "lower edge of the ears", 0.3, "REAR"),
        ear_z1=ph(16.5, "upper edge of the ears", 0.3, "REAR"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[18.2, 5.3, 0.1], at=[0.35, -0.2, 0], r=0.6, colour="#050506"),
            dict(box=[11.52, 10.55, 8.6], at=[0, 0, -8], r=0.4, bevel=0.2),
            dict(box=[8.45, 7.78, 9], at=[0, 0, -7.4], r=0.4, cut=True),
            dict(box=[5.6, 3.18, 7.4], at=[0, -0.8, -7.6], colour="#141416"),
        ],
        base="black wall panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="steel shell, black tongue",
    colour="#c9c8cc",
    finish="light grey metal face",
    standard="usb-b-receptacle",
    refs=[("REAR", "socket over the word USB"), ("DREAR", "smaller copy")],
    detail=["The opening in the wall panel is wider in its middle, so a dark ear shows on both sides of the metal face."],
    build=["Shared USB-B socket; the two upper corners of its opening are cut at an angle.", "Dark ears left and right."],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(
        w=ph(3.4, "slot stands upright", 0.2, "REAR"),
        hgt=ph(7.3, "slot, z 10.0 to 17.3", 0.3, "REAR"),
        protrude=est(0.1, "an opening in the wall", 0.1),
        recess=est(4.0, "usual depth of such a slot", 2),
    ),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids", solids=[dict(box=[3.4, 7.3, 0.1], r=0.9)], base="black wall panel", c="photo", src="REAR", tol=0.3
    ),
    material="opening in the wall panel",
    colour="#050506",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR", "slot over the padlock sign"), ("DREAR", "smaller copy")],
    build=["Upright rounded slot cut through the wall panel."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=R["serial"].w, hgt=ph(5.9, "white sticker", 0.3, "REAR"), protrude=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="solids", solids=[dict(box=[30.09, 5.9, 0.1], r=0.8)], base="black wall panel", c="photo", src="REAR", tol=0.3
    ),
    material="paper or film sticker",
    colour="#d5d4de",
    finish="matt white",
    detail=["Leave it blank or use an invented number: never copy the number of the real unit."],
    refs=[("REAR", "white sticker in a printed frame"), ("DREAR", "smaller copy")],
    build=["Thin white label in the printed frame."],
)

# ---- 4. places: case pieces ---------------------------------------------------------------------------------------------------
MX, MY0 = W / 2, D / 2
WALL_R, WALL_F = round(s, 2), round(DL - s, 2)  # y of the black rear and front wall panel
P.place("case_frame", "case", MX, MY0, ph(Z0, "lowest point of the corner posts", 0.3, "FRONT+REAR"))
P.place(
    "front_panel",
    "front_wall",
    MX,
    ph(WALL_F - t, "back of the sheet", 0.8, "ANGLE"),
    ph((FP["z0"] + FP["z1"]) / 2, "middle of the panel", 0.2, "FRONT"),
    face="front",
    parent="case",
)
P.place(
    "rear_panel",
    "rear_wall",
    ph((16.3 + 410.2) / 2, "middle of the panel", 0.3, "REAR"),
    ph(WALL_R + t, "back of the sheet, taken as deep as at the front", 1.0, "REAR"),
    ph((4.5 + IZ) / 2, "middle of the panel", 0.2, "REAR"),
    face="rear",
    parent="case",
)
for n, x in (("left", s + t), ("right", WL - s - t)):
    P.place(
        "end_panel",
        f"{n}_wall",
        est(x, "taken as at the front", 2),
        MY0,
        est((2.0 + IZ) / 2, "taken as at the front", 1.5),
        face=n,
        parent="case",
    )
P.place("bottom_plate", "bottom", MX, MY0, FOOT, parent="case")
P.place("top_cover", "faceplate", MX, MY0, H - 1.5, parent="case")
for i, (x, y) in enumerate(FXY):
    P.place(
        "foot",
        f"foot_{i + 1}",
        ph(x, "front and rear picture, both sides", 1.5, "FRONT+REAR"),
        est(y, "just behind the wall panel; the distance cannot be read from a straight picture", 8),
        0,
        parent="bottom",
    )
for i in range(1, 12):
    q = T[f"s{i}"]
    P.place(
        "panel_screw",
        f"panel_screw_{i}",
        q.x,
        q.y,
        H,
        face="top",
        rot=(17 * i * i) % 90,
        parent="faceplate",
        note="how far each one is turned is free",
    )
for i, n in enumerate(("s_mic1", "s_mic2", "s_xL1", "s_xL2", "s_xR1", "s_xR2", "s_rB", "s_rA", "s_rBo")):
    P.place(
        "socket_screw",
        "rear." + n.replace("s_", "screw_"),
        R[n].x,
        ph(WALL_R, "they stand on the rear wall panel", 1.0, "REAR"),
        R[n].z,
        face="rear",
        rot=(23 * i * i) % 90,
        parent="rear_wall",
    )

# ---- places: the two decks -------------------------------------------------------------------------------------------------------
ROW = "regular row fitted to the measured keys, largest miss 0.2 mm, moved back for the height"
MODES = ("HOT CUE", "SLICER", "AUTO LOOP", "ROLL")
LIT = ("#8cef83", None, None, None)
for c, sec, m0, mp, p0 in (("A", "deck_left", 51.53, 27.145, 52.0), ("B", "deck_right", 294.15, 27.134, 294.42)):
    n = "left" if c == "A" else "right"
    P.place(
        "pad_module",
        f"{sec}.module",
        ph(92.05 if c == "A" else 334.95, "middle of its foot", 0.3, "TOP"),
        ph(mid, "middle of its foot", 0.3, "TOP"),
        H,
        parent="faceplate",
    )
    for i, name in enumerate(MODES):
        P.put(
            "key_mode",
            f"{sec}.mode_{name.lower().replace(' ', '_')}",
            (ph(m0 + mp * i, ROW, 0.25, "TOP"), ph(17.65, ROW, 0.25, "TOP")),
            sec,
            f"{name.title()} mode",
            label=name,
            sublabel="SAMPLER" if i == 0 else None,
            light="#8cef83",
            stands_in="pad module",
        )
    for i in range(8):
        P.put(
            "pad",
            f"{sec}.pad{i + 1}",
            (ph(p0 + 27.0 * (i % 4), ROW, 0.25, "TOP"), ph(61.65 + 27.5 * (i // 4), ROW, 0.25, "TOP")),
            sec,
            f"Pad {i + 1}",
            label="CLEAR",
            sublabel=("1", "2", "3", "4", "5", "6", "PREV", "NEXT")[i],
            light="#fbea7e",
            stands_in="pad module",
        )
    P.put(
        "touch_strip",
        f"{sec}.strip",
        lift(T[f"{c}_strip"], 8.1),
        sec,
        "Touch strip: parameter, stylus drop",
        label="PARAMETER",
        sublabel="STYLUS DROP",
        z_base=round(Hf + 8.02, 2),
        stands_in="pad module",
    )
    P.place("encoder_ring", f"{sec}.pad_fx_ring", *lift(T[f"{c}_padfx"], 0.5), H, parent="faceplate")
    P.put(
        "knob_encoder",
        f"{sec}.pad_fx",
        lift(T[f"{c}_padfx"], 0.5),
        sec,
        "Pad FX: turn to select, press for on",
        label="PAD FX",
        sublabel="BEATS / P2",
        light="#e8203a",
    )
    q = T[f"{c}_tempo_slot"]
    P.put(
        "tempo_cap",
        f"{sec}.tempo",
        (q.x, ph(float(q.y) - 0.3, "cap at the middle of its travel, as on the maker's picture", 0.4, "TOP")),
        sec,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
    )
    P.put(
        "key_small",
        f"{sec}.range",
        lift(T[f"{c}_range"], 1.25),
        sec,
        "Tempo range; with SHIFT key lock",
        label="RANGE",
        sublabel="KEY LOCK",
    )
    P.put("key_long", f"{sec}.shift", lift(T[f"{c}_shift"], 1.25), sec, "Shift", label="SHIFT")
    P.put("key_long", f"{sec}.vinyl", lift(T[f"{c}_vinyl"], 1.25), sec, "Vinyl mode", label="VINYL", light="#ffc365")
    P.put("knob_depth", f"{sec}.fx_depth", lift(T[f"{c}_depth"], 0.3), sec, "FX depth", label="DEPTH")
    P.put(
        "knob_fxsel", f"{sec}.fx_select", lift(T[f"{c}_fxsel"], 0.3), sec, "FX select", label="FX SELECT", sublabel="BEATS / P2"
    )
    P.put("key_small", f"{sec}.fx_on", lift(T[f"{c}_fxon"], 1.25), sec, "FX on / off", label="FX ON/OFF")
    for a, name, word, light in (
        ("sync", "Sync", "SYNC", "#f1c79a"),
        ("cue", "Cue", "CUE", "#f1c79a"),
        ("play", "Play / pause", None, "#aad5a1"),
    ):
        P.put(
            "key_transport",
            f"{sec}.{a}",
            lift(T[f"{c}_{a}"], 1.7),
            sec,
            name,
            light=light,
            **(dict(cap_text=word) if word else dict(cap_icon="play_pause")),
        )
    # jog wheel: pieces on one axis
    jx, jy = ph(JX[c], "axis, mean of five circles, moved back for their heights", 0.2, "TOP"), ph(
        JY, "axis, mean of five circles, moved back for their heights", 0.2, "TOP"
    )
    P.put("jog_ring", f"{sec}.jog", (jx, jy), sec, "Jog wheel, touch top")
    P.place("jog_base", f"{sec}.jog_base", jx, jy, H, parent="faceplate")
    face = ph(Hf + 8.5, "upper face of the acrylic ring", 0.3, "FRONT+REAR")
    for part in ("jog_plate", "jog_window", "jog_centre", "jog_dial"):
        P.place(part, f"{sec}.{part}", jx, jy, face, rot=-1.2, parent=f"{sec}.jog")
    for i in range(5):
        a = math.radians(10.9 + 72 * i)
        P.place(
            "jog_screw_small",
            f"{sec}.jog_screw_{i + 1}",
            ph(JX[c] + 57.7 * math.sin(a), "on a circle of r 57.7, 72 degrees apart", 0.25, "TOP"),
            ph(JY - 57.7 * math.cos(a), "on a circle of r 57.7, 72 degrees apart", 0.25, "TOP"),
            est(Hf + 9.25, "head almost level with the plate", 0.4),
            face="top",
            rot=(31 * (i + 1) ** 2) % 90,
            parent=f"{sec}.jog",
        )
    for i in range(3):
        a = math.radians(-1.2 + 120 * i)
        P.place(
            "jog_screw_large",
            f"{sec}.jog_bolt_{i + 1}",
            ph(JX[c] + 22.95 * math.sin(a), "on a circle of r 22.95, 120 degrees apart", 0.25, "TOP"),
            ph(JY - 22.95 * math.cos(a), "on a circle of r 22.95, 120 degrees apart", 0.25, "TOP"),
            est(Hf + 9.1, "head stands 0.6 above the middle plate", 0.5),
            face="top",
            rot=(37 * (i + 1) ** 2) % 90,
            parent=f"{sec}.jog",
        )

# ---- places: mixer -------------------------------------------------------------------------------------------------------------------
for c, ch in (("A", 1), ("B", 2)):
    P.put("knob_trim", f"mixer.trim_{ch}", lift(T[f"{c}_trim"], 0.3, 0.4), "mixer", f"Trim, channel {c}", label="TRIM")
    for e in ("high", "mid", "low"):
        P.put("knob_eq", f"mixer.{e}_{ch}", lift(T[f"{c}_{e}"], 0.3), "mixer", f"{e.title()}, channel {c}", label=e.upper())
    P.put(
        "source_switch",
        f"mixer.source_{ch}",
        T[f"{c}_src"],
        "mixer",
        f"Source, channel {c}: PC or MIXER",
        label="PC",
        sublabel="MIXER",
        position="PC (rear)" if c == "A" else "MIXER (front)",
        rot_deg=None if c == "A" else 180,
    )
    P.put(
        "led_dot", f"mixer.source_led_{ch}", T[f"led_{c}"], "mixer", f"Lamp: channel {c} hears the MIXER inputs", light="#e0262e"
    )
    q = T[f"{c}_ch_slot"]
    P.put(
        "fader_cap",
        f"mixer.fader_{ch}",
        (q.x, ph(198.45, "cap on the second line of the scale, as on the maker's picture", 0.4, "TOP")),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=q.x, y0=q.y0, y1=q.y1, w=q.w),
    )
P.put("led_dot", "mixer.data_send", T["led_data"], "mixer", "Lamp: data send", label="DATA SEND", light="#e0262e")
P.put("knob_eq", "mixer.master", lift(T["master"], 0.3), "mixer", "Master level", label="MASTER")
P.place("encoder_ring", "mixer.scroll_ring", *lift(T["scroll"], 0.5), H, parent="faceplate", note="glows white here")
P.put(
    "knob_encoder",
    "mixer.scroll",
    lift(T["scroll"], 0.5),
    "mixer",
    "Scroll: turn to browse, press for the next tab",
    label="SCROLL",
    sublabel="TAB",
    light="#f4f6ff",
)
for part, id, f, name, word, sub in (
    ("key_small", "back", "back", "Back", "BACK", None),
    ("key_small", "fwd", "fwd", "Forward", "FWD", None),
    ("key_small", "view", "view", "View", "VIEW", None),
    ("key_long", "area", "area", "Area", "AREA", None),
    ("key_long", "sort", "sort", "Sort", "SORT", None),
    ("key_long", "cue_1", "cueA", "Headphone cue A; with JOG SCROLL load A", "CUE A", "LOAD A"),
    ("key_long", "cue_2", "cueB", "Headphone cue B; with JOG SCROLL load B", "CUE B", "LOAD B"),
    ("key_small", "jog_scroll", "jogscroll", "Jog scroll", "JOG SCROLL", None),
):
    P.put(part, f"mixer.{id}", lift(T[f], 1.25), "mixer", name, label=word, sublabel=sub)
P.put(
    "meter_lens",
    "mixer.level_meter",
    T["meter"],
    "mixer",
    "Level meter, A left, B right",
    leds=dict(
        count=12,
        pitch=6.41,
        y0=165.8,
        columns=[209.71, 217.74],
        w=1.64,
        d=4.09,
        colors=["#e8504a", "#e8504a", "#f6b35c"] + ["#46c67a"] * 9,
        shape="rect",
    ),
)
q = T["xf_slot"]
P.put(
    "fader_cap",
    "mixer.crossfader",
    (ph(213.6, "middle line of the scale", 0.3, "TOP"), ph(268.5, "slot", 0.2, "TOP")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=ph(268.5, "slot", 0.2, "TOP"), x0=q.x0, x1=q.x1, w=ph(3.0, "slot without its bevel", 0.4, "TOP")),
)

# ---- places: front and rear wall ---------------------------------------------------------------------------------------------------------
for f, id, name, word in (
    ("trimL", "touch_left", "Touch sensor adjust, left jog", "TOUCH SENSOR ADJ L"),
    ("trimR", "touch_right", "Touch sensor adjust, right jog", "TOUCH SENSOR ADJ R"),
    ("trimC", "cf_curve", "Crossfader curve", "C.F.CURVE"),
    ("trimI", "if_curve", "Input fader curve", "I.F.CURVE"),
):
    P.put(
        "trimmer",
        f"front.{id}",
        (F[f].x, ph(15.9, "all four on one line", 0.2, "FRONT")),
        "front",
        name,
        face="front",
        face_y=WALL_F,
        named_on_top=word,
    )
for f, id, name, word in (
    ("nutMix", "cue_mix", "Headphones: cue or master", "CUE / MASTER"),
    ("nutLvl", "phones_level", "Headphones level", "LEVEL"),
):
    P.put("panel_knob", f"front.{id}", (F[f].x, F[f].z), "front", name, face="front", face_y=WALL_F, named_on_top=word)
    P.place(
        "pot_nut", f"front.{id}_nut", F[f].x, WALL_F, F[f].z, face="front", rot=12 if id == "cue_mix" else 40, parent="front_wall"
    )
P.put(
    "phones_35",
    "front.phones_35",
    (F["j35_hole"].x, F["j35_hole"].z),
    "front",
    "Headphones, 3.5 mm",
    face="front",
    face_y=WALL_F,
    named_on_top="headphone sign",
)
P.put(
    "jack_635",
    "front.phones_635",
    (F["j63_hole"].x, F["j63_hole"].z),
    "front",
    "Headphones, 6.35 mm",
    face="front",
    face_y=WALL_F,
    named_on_top="headphone sign",
)
RY = dict(face="rear", face_y=WALL_R)
for i, (f, id, name, word) in enumerate(
    (
        ("mic2_level_nut", "mic2_level", "MIC 2 level", "LEVEL"),
        ("mic1_level_nut", "mic1_level", "MIC 1 level", "LEVEL"),
        ("trimB_nut", "trim_b", "Pre-trim, input B", "PRE-TRIM"),
        ("trimA_nut", "trim_a", "Pre-trim, input A", "PRE-TRIM"),
        ("booth_level_nut", "booth_level", "Booth level", "LEVEL"),
    )
):
    P.put("panel_knob", f"rear.{id}", (R[f].x, R[f].z), "rear", name, label=word, **RY)
    P.place("pot_nut", f"rear.{id}_nut", R[f].x, WALL_R, R[f].z, face="rear", rot=(5, 33, 52, 20, 43)[i], parent="rear_wall")
P.put(
    "jack_635",
    "rear.mic2",
    (ph(378.4, "bore and washer", 0.3, "REAR"), R["mic2_hole"].z),
    "rear",
    "MIC 2, 6.35 mm",
    label="MIC 2",
    **RY,
)
P.put("xlr_female", "rear.mic1", (R["micx_flange"].x, R["micx_flange"].z), "rear", "MIC 1, XLR", label="MIC 1", **RY)
P.put(
    "xlr_male",
    "rear.master_l",
    (R["xL_bore"].x, R["xL_flange"].z),
    "rear",
    "Master out, left",
    label="MASTER OUT (BAL.)",
    sublabel="L",
    **RY,
)
P.put(
    "xlr_male",
    "rear.master_r",
    (R["xR_bore"].x, R["xR_flange"].z),
    "rear",
    "Master out, right",
    label="MASTER OUT (BAL.)",
    sublabel="R",
    **RY,
)
for part, f, id, name, word in (
    ("rca_red", "rBL_bar", "input_b_l", "Input B, left", "INPUT B"),
    ("rca_white", "rBR_bar", "input_b_r", "Input B, right", "INPUT B"),
    ("rca_red", "rAL_bar", "input_a_l", "Input A, left", "INPUT A"),
    ("rca_white", "rAR_bar", "input_a_r", "Input A, right", "INPUT A"),
    ("rca_red", "rOL_bar", "booth_l", "Booth out, left", "BOOTH OUT"),
    ("rca_white", "rOR_bar", "booth_r", "Booth out, right", "BOOTH OUT"),
):
    P.put(part, f"rear.{id}", (R[f].x, R[f].z), "rear", name, label=word, sublabel="L" if part == "rca_red" else "R", **RY)
P.put(
    "phono_key", "rear.phono_b", (R["btnB"].x, R["btnB"].z), "rear", "PHONO / LINE, input B", label="PHONO", sublabel="LINE", **RY
)
P.put(
    "phono_key", "rear.phono_a", (R["btnA"].x, R["btnA"].z), "rear", "PHONO / LINE, input A", label="PHONO", sublabel="LINE", **RY
)
P.put("ground_post", "rear.ground", (R["gnd"].x, R["gnd"].z), "rear", "Ground post", **RY)
P.put(
    "dc_jack",
    "rear.dc",
    (ph(83.95, "face of the socket", 0.2, "REAR"), ph(13.45, "face of the socket", 0.2, "REAR")),
    "rear",
    "DC 7.5 V in",
    label="ADAPTOR",
    sublabel="DC 7.5V 1000mA",
    **RY,
)
P.put("power_switch", "rear.power", (R["power"].x, R["power"].z), "rear", "Power switch", label="POWER", sublabel="OFF ON", **RY)
P.put("usb_b", "rear.usb", (R["usb"].x, R["usb"].z), "rear", "USB", label="USB", **RY)
P.put("lock_slot", "rear.lock", (R["lock"].x, ph(13.65, "slot, z 10.0 to 17.3", 0.2, "REAR")), "rear", "Security lock slot", **RY)
P.put("serial_label", "rear.serial", (R["serial"].x, R["serial"].z), "rear", "Serial number label", **RY)

# ---- 5. printing on the top: the box round every word was found on the straight-on picture, +-0.15 mm ------------------------------------
BOX = {q["id"]: [q["x0"], q["y0"], q["x1"], q["y1"]] for q in json.load(open(f"{RAW}/work/words-top.json"))}
BOX.update(
    {  # boxes that had caught a neighbour, read again by eye
        "L.shift_f": [102.3, 108.5, 129.0, 119.5],
        "R.shift_f": [298.3, 108.3, 324.9, 119.2],
        "L.keylock": [9.4, 139.6, 27.1, 143.1],
        "M.push": [208.4, 98.0, 210.7, 101.6],
        "M.tab": [212.0, 99.4, 218.4, 101.6],
        "R.tempo": [420.0, 75.12, 422.5, 85.75],
        "M.loadb": [220.1, 124.25, 231.4, 126.6],
        "R.cuemas": [292.6, 284.1, 310.4, 286.3],
        "R.lvl": [327.4, 284.38, 335.2, 286.25],
        "M.model": [193.4, 141.4, 233.4, 149.3],
    }
)
ML = 8.1


def spot(id, level):
    b = BOX[id] if isinstance(id, str) else id
    return lift_box(b, level) if level else [round(v, 2) for v in b]


def say(text, id, color=WHITE, level=None, **k):
    b = spot(id, level)
    tall_ = round((b[2] - b[0]) if k.get("rot_deg") else (b[3] - b[1]), 2)
    P.print(
        "printed_text",
        b,
        "TOP",
        text=text,
        size_mm=tall_,
        text_size=round(tall_ / 0.716, 2),
        color=color,
        **(dict(level=level) if level else {}),
        **k,
    )


def field(text, id, color, ink, level=None, **k):
    P.print(
        "printed_box",
        spot(id, level),
        "TOP",
        text=text,
        text_color=ink,
        color=color,
        corner_r=k.pop("corner_r", 0.4),
        **(dict(level=level) if level else {}),
        **k,
    )


def lines(points, color=WHITE, mm=0.4, level=None, **k):
    pts = [lift_box(list(p) * 2, level)[:2] if level else [round(p[0], 2), round(p[1], 2)] for p in points]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    P.print(
        "printed_lines",
        [min(xs), min(ys), max(xs), max(ys)],
        "TOP",
        points=pts,
        line_mm=mm,
        color=color,
        **(dict(level=level) if level else {}),
        **k,
    )


def ring(id, color=WHITE, full=False, **k):
    x0, y0, x1, y1 = BOX[id]
    cx, cy, r = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0 + y1 - y0) / 4
    if full:
        P.print(
            "printed_dots",
            [x0, y0, x1, y1],
            "TOP",
            points=[[round(cx, 2), round(cy, 2)]],
            dot_mm=round(2 * r, 2),
            color=color,
            note="full disc: the upper end of the knob's travel",
            **k,
        )
    else:
        P.print(
            "printed_arc",
            [x0, y0, x1, y1],
            "TOP",
            centre=[round(cx, 2), round(cy, 2)],
            r_outer=round(r, 2),
            w_centre=0.45,
            w_ends=0.45,
            arcs=[dict(a0=0, a1=360)],
            color=color,
            note="open ring: the lower end of the knob's travel",
            **k,
        )


def arrow(id, left, level=None):
    x0, y0, x1, y1 = BOX[id]
    y, a, b = (y0 + y1) / 2, (x0 if left else x1), (x1 if left else x0)
    lines([[a, y], [b, y]], mm=0.35, level=level, arrow_head=dict(at="left" if left else "right", len_mm=3.0, w_mm=1.5))


for c in "LR":
    o = 0 if c == "L" else 1
    turn = -90 if c == "L" else 90
    for id, word in (("padfx", "PAD FX"), ("select", "SELECT"), ("on", "ON"), ("vinyl", "VINYL"), ("range", "RANGE")):
        say(word, f"{c}.{id}")
    say(
        "TEMPO",
        f"{c}.tempo",
        rot_deg=turn,
        note="written upright: letter tops point "
        + ("left, read from the front to the rear" if turn < 0 else "right, read from the rear to the front"),
    )
    P.print("printed_icon", spot(f"{c}.selarrow", None), "TOP", icon="turn arrow (flat loop with one head)", color=WHITE)
    P.print("printed_icon", spot(f"{c}.push", None), "TOP", icon="press sign (small arrow down onto a knob outline)", color=WHITE)
    field("BEATS / P2", f"{c}.beats", GREY, "#050505")
    field("KEY LOCK", f"{c}.keylock", GREY, "#050505")
    P.print(
        "printed_fill",
        spot(f"{c}.shift_f", None),
        "TOP",
        color="#585856",
        corner_r=0.3,
        note="grey field that carries the SHIFT key and its name",
    )
    say("SHIFT", f"{c}.shift_t", color="#0a0a0a")
    # scale of the tempo slider: eleven lines left and right of the slot, the middle one is longer on the side of the module
    y0 = 49.8 if c == "L" else 50.4
    xs = ((8.7, 16.4), (20.5, 28.2)) if c == "L" else ((399.1, 406.6), (411.0, 418.6))
    for i in range(11):
        y = round(y0 + 6.03 * i, 2)
        for k, (a, b) in enumerate(xs):
            if i == 5:
                a, b = (a, 30.1) if c == "L" and k == 1 else (397.3, b) if c == "R" and k == 0 else (a, b)
            P.print(
                "printed_line",
                [a, round(y - 0.18, 2), b, round(y + 0.18, 2)],
                "TOP",
                color="#e6e6e0",
                line_mm=0.36,
                scale_of="deck_left.tempo" if c == "L" else "deck_right.tempo",
            )
    for sign, id in (("−", "minus"), ("+", "plus")):
        say(sign, f"{c}.{id}")
    # words on the pad module, 8.1 mm above the faceplate
    for i, word in enumerate(MODES):
        say(word, f"{c}.mode{i}", level=ML)
    field("SAMPLER", f"{c}.sampler", GREEN, "#083114", ML)
    say("PARAMETER", f"{c}.param", level=ML)
    field("STYLUS DROP", f"{c}.stylus", "#eef1f4", "#2a2e32", ML)
    for id, left in (("parl", True), ("parr", False), ("styl", True), ("styr", False)):
        arrow(f"{c}.{id}", left, ML)
    for i, word in enumerate(("1", "2", "3", "4", "5", "6", "PREV", "NEXT")):
        px = (42.0 if c == "L" else 284.95) + 27.17 * (i % 4)
        px += {4: 0.25, 5: 0.25, 6: -0.15, 7: -0.35}.get(i, 0)
        py = 73.35 if i < 4 else 100.95
        wide, end = (12.75, 18.05) if i < 6 else (11.4, 19.0)
        field(
            "CLEAR",
            [px, py, px + wide, py + 2.95],
            "#e3e8ec",
            "#2a2e32",
            ML,
            shape="its right end is cut at an angle, 1.3 mm over the height",
        )
        a, b = px + wide + 0.35, px + end
        lines(
            [[a, py + 0.1], [b, py + 0.1], [b, py + 2.85], [a - 1.3, py + 2.85], [a, py + 0.1]],
            color=GREEN,
            mm=0.3,
            level=ML,
            note="outlined tab, corners rounded 0.4 mm on the right",
        )
        tw = 1.35 if i < 6 else 5.0
        m = (a - 0.65 + b) / 2 + 0.1
        say(word, [m - tw / 2, py + 0.55, m + tw / 2, py + 2.4], color=GREEN, level=ML)
    # effect section in red; the right deck is the mirror image of the left one
    X = (lambda x: x) if c == "L" else (lambda x: 427.0 - x)
    cx = 147.4 if c == "L" else 279.6
    say("DEPTH", f"{c}.depth", color=RED)
    say("FX SELECT", f"{c}.fxsel", color=RED)
    say("FX ON/OFF", f"{c}.fxon", color=RED)
    field("BEATS / P2", f"{c}.fxbeats", GREY, "#050505")
    P.print(
        "printed_arc",
        [cx - 10.92, 114.17, cx + 10.92, 136.01],
        "TOP",
        centre=[cx, 125.1],
        r_outer=10.92,
        w_centre=0.47,
        w_ends=0.47,
        arcs=[dict(a0=0, a1=360)],
        color=RED,
    )
    ring(f"{c}.dep0", RED)
    ring(f"{c}.dep1", RED, True)
    lines(
        [[X(153.9), 116.3], [X(159.0), 116.3], [X(160.6), 116.9], [X(172.5), 123.5]],
        RED,
        0.45,
        note="from the ring to the words FX SELECT",
    )
    lines(
        [
            [X(181.2), 128.4],
            [X(183.0), 129.3],
            [X(184.0), 130.4],
            [X(184.3), 131.9],
            [X(184.3), 165.2],
            [X(183.9), 166.1],
            [X(183.0), 166.5],
            [X(166.2), 166.5],
            [X(165.3), 166.1],
            [X(164.9), 165.2],
            [X(164.9), 140.2],
            [X(164.5), 138.9],
            [X(163.4), 137.9],
            [X(158.4), 134.7],
            [X(157.0), 134.1],
            [X(153.9), 134.1],
        ],
        RED,
        0.45,
        note="one line round FX SELECT and FX ON/OFF and back to the ring, corners rounded",
    )
    # curved band on the jog wheel
    a0, a1 = (214, 237) if c == "L" else (123, 146)
    wx = JX["A" if c == "L" else "B"]
    band = [wx - 62.7, JY + 40, wx - 40, JY + 62] if c == "L" else [wx + 40, JY + 40, wx + 62.7, JY + 62]
    P.print(
        "printed_arc",
        band,
        "TOP",
        centre=[wx, JY],
        r_outer=74.7,
        w_centre=3.3,
        w_ends=3.3,
        arcs=[dict(a0=a0, a1=a1, w0=3.3, w1=3.3)],
        color="#8a8a88",
        note="grey band with square ends; a thin black arrow 5 mm long at each end points outward along the band",
    )
    m = (a0 + a1) / 2
    P.print(
        "printed_arc_text",
        band,
        "TOP",
        text="BEAT SKIP",
        centre=[wx, JY],
        r_mm=74.1,
        from_deg=m + 5.7,
        to_deg=m - 5.7,
        size_mm=2.1,
        reads="from outside",
        color="#0a0a0a",
    )
for c in "AB":
    for word in ("TRIM", "HIGH", "MID", "LOW"):
        say(word, f"{c}.{word}")
    for i in range(4):
        ring(f"{c}.o{i}")
        ring(f"{c}.d{i}", full=True)
    say("PC", f"{c}.pc")
    say("MIXER", f"{c}.mixer")
    say(c, f"{c}.{c}")
    x0, x1 = (191.95, 193.7) if c == "A" else (235.4, 233.7)
    lines([[x0, 37.0], [x0, 40.85], [x1, 40.85]], mm=0.4, note="leads from the word MIXER to the lamp")
    d = 0 if c == "A" else 57.95
    for y in (185.2, 198.8, 230.3):
        for a, b in ((172.1, 181.4), (186.9, 196.2)):
            P.print(
                "printed_line",
                [round(a + d, 2), y - 0.18, round(b + d, 2), y + 0.18],
                "TOP",
                color="#e6e6e0",
                line_mm=0.36,
                scale_of=f"mixer.fader_{1 if c == 'A' else 2}",
            )
say("MASTER", "M.master")
ring("M.o")
ring("M.d", full=True)
for word, id in (
    ("DATA SEND", "data"),
    ("AREA", "area"),
    ("VIEW", "view"),
    ("SORT", "sort"),
    ("BACK", "back"),
    ("FWD", "fwd"),
    ("SCROLL", "scroll"),
    ("TAB", "tab"),
    ("CUE A", "cuea"),
    ("JOG SCROLL", "jogs"),
    ("CUE B", "cueb"),
    ("LOAD A", "loada"),
    ("LOAD B", "loadb"),
):
    say(word, f"M.{id}")
lines([[235.4, 16.95], [250.75, 16.95]], color="#a9afa8", mm=0.35, note="line under DATA SEND that starts at the lamp")
P.print("printed_icon", BOX["M.push"], "TOP", icon="press sign (small arrow down onto a knob outline)", color=WHITE)
for x0, x1, x2, x3 in ((190.7, 194.7, 207.4, 211.7), (215.1, 219.3, 231.8, 236.2)):
    lines([[x0, 122.4], [x0, 125.5], [x1, 125.5]], mm=0.45)
    lines([[x2, 125.5], [x3, 125.5], [x3, 122.4]], mm=0.45, note="bracket that ties the CUE key and JOG SCROLL together: LOAD")
for x in (191.1, 213.6, 236.1):
    for a, b in ((256.6, 266.0), (271.5, 281.0)):
        P.print("printed_line", [x - 0.18, a, x + 0.18, b], "TOP", color="#e6e6e0", line_mm=0.36, scale_of="mixer.crossfader")
for word, id in (
    ("TOUCH SENSOR ADJ", "L.touch"),
    ("L", "L.touchL"),
    ("R", "L.touchR"),
    ("C.F.CURVE", "L.cf"),
    ("I.F.CURVE", "L.if"),
    ("CUE / MASTER", "R.cuemas"),
    ("LEVEL", "R.lvl"),
):
    say(word, id, belongs_to="controls of the front wall under it")
lines([[80.75, 285.0], [86.0, 285.0]], mm=0.3)
lines([[80.8, 286.7], [85.3, 285.05]], mm=0.3)
lines([[86.0, 286.7], [81.5, 285.05]], mm=0.3, note="sign: soft crossfader curve")
lines([[89.25, 286.75], [90.2, 285.0], [94.0, 285.0], [94.6, 286.75]], mm=0.3, note="sign: hard crossfader curve")
lines([[101.5, 286.7], [104.0, 286.6], [105.4, 286.0], [106.5, 284.9]], mm=0.3, note="sign: soft fader curve")
lines([[109.5, 286.75], [110.4, 285.0], [114.5, 285.0]], mm=0.3, note="sign: hard fader curve")
lines([[311.4, 285.3], [326.3, 285.3]], color="#babab7", mm=0.35)
lines([[336.0, 285.3], [349.2, 285.3]], color="#babab7", mm=0.35)
for id in ("R.t1", "R.t2"):
    x0, y0, x1, y1 = BOX[id]
    lines(
        [[x0 + 0.2, y0 + 0.2], [x1 - 0.2, y0 + 0.2], [(x0 + x1) / 2, y1 - 0.2], [x0 + 0.2, y0 + 0.2]],
        mm=0.35,
        note="small full triangle that points down to a headphone jack",
    )
P.print("printed_icon", BOX["R.hp"], "TOP", icon="headphones", color=WHITE)
P.brand([162.1, 4.6, 195.8, 12.0], "TOP", "maker logo, red")
P.brand([239.6, 5.75, 265.6, 12.0], "TOP", "software partner logo, white")
P.brand([193.2, 141.4, 233.4, 153.3], "TOP", "model name and product line, white")
for c in "AB":  # dark words on the middle plate of the jog wheel
    j = dict(centre=[JX[c], JY], size_mm=2.3, color="#3b3b3d", level=9.7)
    b = [JX[c] - 25, JY - 25, JX[c] + 25, JY + 25]
    P.print("printed_arc_text", b, "TOP", text="LOOSEN", r_mm=22.0, from_deg=16, to_deg=40, **j)
    P.print("printed_arc_text", b, "TOP", text="TIGHTEN", r_mm=22.0, from_deg=76, to_deg=100, **j)
    P.print("printed_arc_text", b, "TOP", text="USB MIDI & AUDIO CONTROLLER", r_mm=22.0, from_deg=132, to_deg=225, **j)
    P.print(
        "printed_arc",
        b,
        "TOP",
        centre=[JX[c], JY],
        r_outer=23.4,
        w_centre=0.3,
        w_ends=0.3,
        arcs=[dict(a0=45, a1=70)],
        color="#3b3b3d",
        level=9.7,
        note="thin double arrow between LOOSEN and TIGHTEN; the maker's company name stands from 264 to 333 degrees: leave it blank",
    )

# ---- printing on the rear wall panel: x as on the top, z above the desk --------------------------------------------------------------------
RB = {q["id"]: [q["x0"], q["z0"], q["x1"], q["z1"]] for q in json.load(open(f"{RAW}/work/words-rear.json"))}
LG = "#c9cbc6"


def back(text, id, z=None, **k):
    b = list(RB[id]) if isinstance(id, str) else list(id)
    b[1], b[3] = z or (b[1], b[3])
    P.print(
        "printed_text",
        b,
        "REAR",
        face="rear",
        text=text,
        size_mm=round(b[3] - b[1], 2),
        text_size=round((b[3] - b[1]) / 0.716, 2),
        color=LG,
        face_y=WALL_R,
        **k,
    )


FOOTLINE = (5.1, 7.2)
for text, id in (
    ("LEVEL", "lvl2"),
    ("MIC 2", "mic2"),
    ("LEVEL", "lvl1"),
    ("MIC 1", "mic1"),
    ("PRE-TRIM", "ptB"),
    ("INPUT B", "inB"),
    ("PRE-TRIM", "ptA"),
    ("INPUT A", "inA"),
    ("LEVEL", "lvlb"),
    ("BOOTH OUT", "booth"),
    ("MASTER OUT (BAL.)", "master"),
    ("USB", "usb"),
):
    back(text, id, FOOTLINE)
back("DC 7.5V", [73.6, 5.1, 83.6, 7.2])
back("1000mA", [60.9, 5.1, 70.2, 7.2])
for z in (5.8, 6.4):
    P.print(
        "printed_line",
        [70.4, z - 0.12, 73.5, z + 0.12],
        "REAR",
        face="rear",
        color=LG,
        line_mm=0.24,
        face_y=WALL_R,
        note="sign for direct current; the lower line is broken in three",
    )
for text, id in (
    ("PHONO", "phB"),
    ("LINE", "liB"),
    ("PHONO", "phA"),
    ("LINE", "liA"),
    ("L", "LB"),
    ("R", "RB"),
    ("L", "LA"),
    ("R", "RA"),
    ("L", "Lo"),
    ("R", "Ro"),
    ("L", "xl"),
    ("R", "xr"),
    ("ADAPTOR", "adap"),
    ("POWER", "pow"),
    ("OFF", "off"),
    ("ON", "on"),
):
    back(text, id)
back("Made in Malaysia", [70.0, 22.6, 89.8, 24.6])
back("SERIAL NO.", [55.8, 22.6, 68.0, 24.6])
for x in (369.16, 324.0, 149.54):
    z = (5.2, 21.3) if x > 330 else (5.1, 27.8)
    P.print("printed_line", [x - 0.27, z[0], x + 0.27, z[1]], "REAR", face="rear", color=LG, line_mm=0.54, face_y=WALL_R)
for x0 in (303.9, 247.9):  # out and in signs of the push switch
    P.print(
        "printed_icon",
        [x0 - 0.1, 19.4, x0 + 2.5, 21.2],
        "REAR",
        face="rear",
        icon="push switch out: raised block on a line",
        color=LG,
        face_y=WALL_R,
    )
    P.print(
        "printed_icon",
        [x0 - 0.1, 16.8, x0 + 2.5, 18.6],
        "REAR",
        face="rear",
        icon="push switch in: small arrow down onto a line",
        color=LG,
        face_y=WALL_R,
    )
P.print(
    "printed_icon",
    [205.5, 17.97, 209.3, 22.07],
    "REAR",
    face="rear",
    icon="ground sign: upright line over three shorter and shorter lines",
    color=LG,
    face_y=WALL_R,
)
P.print("printed_line", [207.1, 5.0, 207.6, 9.0], "REAR", face="rear", color=LG, line_mm=0.5, face_y=WALL_R)
P.print(
    "printed_icon",
    [85.1, 4.5, 95.6, 7.8],
    "REAR",
    face="rear",
    icon="plug polarity: plus on the outside (left as you look at it), minus at the pin",
    color=LG,
    face_y=WALL_R,
)
P.print("printed_icon", [30.2, 4.57, 33.7, 9.37], "REAR", face="rear", icon="padlock (draw a plain one)", color=LG, face_y=WALL_R)
P.print(
    "printed_lines",
    [18.0, 21.97, 54.9, 29.0],
    "REAR",
    face="rear",
    points=[[54.6, 29.0], [54.6, 22.2], [18.3, 22.2], [18.3, 29.0]],
    line_mm=0.5,
    color=LG,
    face_y=WALL_R,
    note="frame round the serial number label, open at the top",
)
P.brand([350.0, 22.7, 379.2, 29.1], "REAR", "maker logo", face="rear")
P.brand([257.3, 22.8, 322.0, 28.0], "REAR", "model name and product line", face="rear")
P.brand([56.3, 25.0, 89.9, 28.6], "REAR", "maker's company name", face="rear")
P.brand([19.5, 4.7, 25.8, 20.6], "REAR", "conformity marks: leave them out", face="rear")

# ---- 6. spare part ------------------------------------------------------------------------------------------------------------------------
P.spare(
    "top_cover",
    "recordcase 0020108343",
    "https://www.recordcase.de/media/54/22/82/1700635744/vestax-face-panel-schwarz58eae2dabbcc1599d9dd6b72b1.jpg?ts=1785299464",
    "https://www.recordcase.de/en/vestax-vci-380-faceplate",
    "the faceplate on its own in black, silver or red, with every opening (the number is the shop's; the site is closed from here, so the picture was not looked at)",
)

# ---- 7. proof ------------------------------------------------------------------------------------------------------------------------------------
for src, path, note in (("TOP", "work/flat.json", ""),):
    if os.path.exists(f"{RAW}/{path}"):
        P.flat_file(src, path, note=note)
for src, path in (
    ("ANGLE", "work/cam-angle.json"),
    ("COVER", "work/cam-cover.json"),
    ("FRONT", "work/cam-front.json"),
    ("REAR", "work/cam-rear.json"),
):
    if os.path.exists(f"{RAW}/{path}"):
        P.camera_file(src, path)
P.gaps = [
    "No bottom picture was found: feet are only seen from the side, their distance from the front and rear edge is an estimate, and screws, vents and label of the bottom are unknown.",
    "No straight picture of the left or right end was found; both ends are only seen at a grazing angle, so their wall panel is taken as at the front.",
    "No inside picture was found (service manual and teardown looked for).",
    "No separate detail picture was found; details were read from the straight 1800 px pictures.",
    "The manual, the quick start guide and the service manual exist online, but their sites cannot be opened from here; the links are in images.json and in the source list of the raw folder. They would give the exploded view, part numbers and the exact sheet thickness.",
    "The spare faceplate (recordcase.de) shows every opening of the panel, also under the pad modules and the jogs; the site is closed from here.",
    "The published height of 60 mm is a round number: the pictures give 58.0 mm for the tall knobs (3.3 % less).",
    "Light rings, LEDs and the lit colours were read from maker pictures that may be retouched.",
]
P.brief = dict(
    summary="A flat two-channel DJ controller in a silver metal frame with a black faceplate: two large jog wheels with a clear acrylic rim, a raised pad module with eight pads on each deck, a narrow mixer in the middle.",
    start_from="Pioneer DJ DDJ-SB3 packet for the general order of the scene; none of its pieces is the same.",
    new_shapes=[
        "Silver frame with four corner posts, windows in all four walls and mitred bevels",
        "Raised pad module with a bent-down rear edge",
        "Jog wheel: clear rim, 14 grooves, light ring window with three seams, torque dial with three bow-shaped hollows",
        "Silver fader cap with one groove round the top and the ends; tempo cap as a saddle",
        "Tall knob with a light ring, ten flat faces and a pointer rib",
    ],
)
P.play = [
    "What a control does is only taken from its printed name and from the two articles; no manual could be opened.",
    "PAD FX: turn to select, press for on; BEATS / P2 is its second function.",
    "Mode keys: HOT CUE, SLICER, AUTO LOOP, ROLL; the one in use lights green, SAMPLER is the second function of HOT CUE.",
    "Touch strip: PARAMETER, and STYLUS DROP as its second function.",
    "Pads: sixteen in all, they feel how hard you hit them and how hard you hold them.",
    "Middle dial of the jog wheel: LOOSEN or TIGHTEN how hard the wheel turns.",
    "PC / MIXER: the channel plays the computer or the unit's own inputs; a lamp shows MIXER.",
    "CUE A or CUE B together with JOG SCROLL loads a track to that deck.",
    "It works as a two-channel mixer without a computer; the effect knobs are then a filter.",
]
P.extra["variants"] = [
    dict(
        name="red faceplate",
        same_body=True,
        differences=["faceplate red instead of black"],
        pictures=["https://djtechtools.com (colour picture, source COLORS)"],
    ),
    dict(
        name="silver faceplate",
        same_body=True,
        differences=["faceplate silver instead of black"],
        pictures=["https://djtechtools.com (colour picture, source COLORS)"],
    ),
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
