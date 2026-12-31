"""Ableton Push 3 packet (controller, with the standalone version as a variant).
Run:  python3 -I packet.py [out folder]      (needs the private raw folder; see sources.json)

All places were read from photographs: eight lit pictures of one unit solved together (JOINT), scaled by the published width of
380 mm, then checked against four sharp straight-down maker pictures (SHOPS) and a maker close-up of the rear wall (VF).
x runs right from the player's left edge, y from the rear edge toward the player, z up from the desk."""

import os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), "ableton-push-3")
P = Packet("ableton-push-3", raw=RAW, kit=KIT)

# ---- sources --------------------------------------------------------------------------------------------------------------
t = lambda n: f"static-thomann_{n}_800.jpg"
P.source("TOP", t(20454646), title="Thomann photo, controller straight from above, lit", tag="photo", tol=0.3)
P.source("REAR", t(20454652), title="Thomann photo, controller straight from behind", tag="photo", tol=0.25)
P.source("BOTTOM", t(20454661), title="Thomann photo, controller straight from below", tag="photo", tol=0.4)
P.source("FRONTHI", t(20454676), title="Thomann photo, controller high from the front")
P.source("REARHI", t(20454681), title="Thomann photo, controller high from behind")
P.source("FR", t(20454632), title="Thomann photo, front and right wall")
P.source("FL", t(20454631), title="Thomann photo, front and left wall")
P.source("RL", t(20454666), title="Thomann photo, rear and left wall")
P.source("CLOSEL", t(20454641), title="Thomann close-up from the front left")
P.source("CLOSER", t(20454651), title="Thomann close-up from the right")
P.source("OFF", t(20454671), title="Thomann photo, unit switched off, with supply and leads")
P.source("S_TOP1", t(20422961), title="Thomann photo, standalone version from above")
P.source("S_TOP2", t(20422972), title="Thomann photo, standalone version from above, second picture")
P.source("S_REAR", t(20422966), title="Thomann photo, standalone version straight from behind")
P.source("KIT1", t(20423236), title="Thomann photo, upgrade kit at an angle: heat sink, battery, processor, SSD")
P.source("KIT2", t(20423241), title="Thomann photo, upgrade kit straight from above")
s_ = "shopify_ableton-push-3-"
P.source(
    "SHOP2",
    s_ + "without-processor-live-suite-row2-pads_f7eeb204-e759-4e5f-85c5-b0.jpg",
    title="Maker picture, controller straight from above, pads view, 1,600 px",
)
P.source(
    "SHOP3",
    s_ + "without-processor-live-suite-row3-audio_4e5d5512-b311-4677-ae07-2.jpg",
    title="Maker picture, controller straight from above, Mix view, 1,600 px",
)
P.source(
    "SHOP4",
    s_ + "without-processor-live-suite-row4-live_17613524-2481-4540-8238-1b.jpg",
    title="Maker picture, controller straight from above, Clip view, 1,600 px",
)
P.source(
    "SHOP5",
    s_ + "without-processor-live-suite-row5-sampler_3c259771-b16b-41fa-8282.jpg",
    title="Maker picture, controller straight from above, sampler view, 1,600 px",
)
P.source(
    "S_PADS",
    s_ + "with-processor-live-suite-row1-pads_c7032c0f-0f57-4ca9-833c-11819.jpg",
    title="Maker picture, standalone version from the front left",
)
P.source(
    "S_ANGLE",
    s_ + "with-processor-live-suite-row4-sampler_a10218d6-461d-4d37-a201-bb.jpg",
    title="Maker picture, standalone version from the rear right, very sharp",
)
P.source("VF", "shopify_videoframe_3285.jpg", title="Maker video still, rear wall close up, 4.9 px per mm")
TH, SH = "https://www.thomann.de/be/ableton_push_3.htm?type=manufacturer", "https://www.djcornerksa.com/products/ableton-push-3"
P.source(
    "JOINT",
    url=TH,
    kind="page",
    title="Thomann product page: eight lit photos of one controller, solved together",
    tag="photo",
    tol=0.2,
    note="one camera for each of TOP, FRONTHI, REARHI, FR, FL, RL, CLOSEL, CLOSER; 81 pad grid points, 62 lit marks and the case outline fitted at once; rest 0.05 to 0.15 px; scale from the published 380 mm",
)
P.source(
    "SHOPS",
    url=SH,
    kind="page",
    title="Shop page with four sharp straight-down maker pictures",
    tag="photo",
    tol=0.2,
    note="SHOP2, SHOP3, SHOP4 and SHOP5, 2.67 px per mm each; read one by one and averaged",
)
P.source("SPEC", url="https://www.ableton.com/en/push/tech-specs/", kind="page", title="Maker: tech specs")
P.source("MANUAL", url="https://www.ableton.com/en/push/manual/", kind="page", title="Maker: Push manual, version 1.2.2")
P.source(
    "UPG",
    url="https://www.ableton.com/en/push/push-upgrade-guide/",
    kind="page",
    title="Maker: upgrade guide with clips of the back plate, screws, plugs, heat sink",
)
P.source(
    "FAQ",
    url="https://help.ableton.com/hc/en-us/articles/8483166334748-Push-3-Technical-FAQ",
    kind="page",
    title="Maker: Push 3 technical FAQ",
)
P.source(
    "SOS",
    url="https://www.soundonsound.com/reviews/ableton-push-3",
    kind="page",
    title="Sound on Sound review, with a picture of the back panel",
)
P.source(
    "MAG",
    url="https://magneticmag.com/2024/02/push-3-standalone-review/",
    kind="page",
    title="Magnetic Magazine review with close-ups of pads, encoders, jog wheel",
)
P.source(
    "REC",
    url="https://www.recordingmag.com/january-2024-ableton-push-3/",
    kind="page",
    title="Recording Magazine review, January 2024",
)
P.source(
    "IFIXIT",
    url="https://www.ifixit.com/News/94064/all-upgrades-should-work-like-abletons-push-3-",
    kind="page",
    title="iFixit: upgrade of a controller, step photos",
)
P.source(
    "MSLINN",
    url="https://www.mslinn.com/av_studio/ableton-push-nvme.html",
    kind="page",
    title="Own photos of an opened standalone unit",
)
P.source(
    "FORUMQ",
    url="https://forum.ableton.com/viewtopic.php?p=1811109",
    kind="page",
    title="Forum: build quality, feel of case, keys and knobs",
)
P.source(
    "FORUMS", url="https://forum.ableton.com/viewtopic.php?p=1837523", kind="page", title="Forum: screw sizes of the back plate"
)
P.source(
    "FORUMJ",
    url="https://forum.ableton.com/viewtopic.php?p=1818333",
    kind="page",
    title="Forum: jog wheel cap is pushed on, very tight",
)
P.source(
    "SWEELEE",
    url="https://www.sweelee.com.sg/products/ableton-push-3-with-live-12-intro",
    kind="page",
    title="Shop page with the screen size",
)
G1, G2 = (
    "https://github.com/danielknng/push3-protocol-docs/blob/HEAD/docs/",
    "https://github.com/federico-pepe/ableton-push-hack/blob/HEAD/docs/",
)
P.source("DISPDOC", url=G1 + "display-protocol.md", kind="page", title="Open notes: display 960 x 160 pixels")
P.source("ENCDOC", url=G1 + "encoders.md", kind="page", title="Open notes: steps per turn of the encoders")
P.source("STRIPDOC", url=G1 + "sysex.md", kind="page", title="Open notes: 31 lights of the touch strip")
P.source(
    "MAPDOC", url=G2 + "push3-button-map.md", kind="page", title="Open notes: MIDI number of every control, tested on the unit"
)
P.source("LEDDOC", url=G2 + "push3-led-colors.md", kind="page", title="Open notes: colours of the lights")
P.source(
    "JOGPRINT",
    url="https://www.printables.com/model/1198753-ableton-push-3-jog-wheel-grip-cover",
    kind="page",
    title="Printed grip cover on the jog wheel (picture only, the model was not used)",
)

J = lambda v, how=None, tol=0.2: photo(v, "JOINT", how, tol)  # the eight solved photos
JS = lambda v, how=None, tol=0.2: photo(v, "JOINT+SHOPS", how, tol)  # confirmed on the four sharp tops
RR = lambda v, how=None, tol=0.25: photo(v, "REAR+RL+REARHI+S_REAR", how, tol)  # rear wall, corrected with the angled pictures
B_ = lambda v, how=None, tol=0.4: photo(v, "BOTTOM", how, tol)

# ---- body -----------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(380, "SPEC"),
    JS(316.55, "case outline in the joint fit; the four sharp tops give the same shape within 0.1 mm", 0.3),
    pub(29, "SPEC", '"Height (body)", feet included: measured 28.5 +- 0.3 from the top edge to the foot'),
)
FOOT = photo(6.25, "REAR+REARHI+FR+FL", "gap between the desk and the bottom plate", 0.25)
RIM, WALLZ, COVER = (
    photo(7.0, "REAR+FR+FL", "lower edge of the case", 0.3),
    photo(9.4, "REAR+FR+FL+RL", "where the straight wall starts to round in", 0.3),
    2.0,
)
hw, hd, HF = float(W) / 2, float(D) / 2, float(H)
CASE, FACE, KEYC, KNOBC = "#2a2e30", "#303437", "#303437", "#24282a"
LIT, OFFC, DIM, RED, GREEN = "#f2f0f3", "#44484b", "#4c5052", "#dc4460", "#3cc8a0"
P.identity = dict(
    brand="Ableton",
    model="Push 3",
    maker="Ableton AG",
    category="pad controller",
    versions=["controller (needs a computer)", "standalone (built-in computer and battery)"],
    year_released=tp(2023, "SOS", "review of the 2023 launch"),
    status="on sale",
    type_plate="HWPU03/00 (bottom print)",
    made_in="China (bottom label)",
    naming='Show as "in the style of a 64-pad controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=J(2.0, "vertical edges of the case", 0.7),
    published=dict(
        width_mm=pub(380, "SPEC"),
        depth_mm=pub(318, "SPEC"),
        height_body_mm=pub(29, "SPEC"),
        height_with_encoders_mm=pub(44.5, "SPEC"),
        weight_controller_kg=pub(3.1, "SPEC"),
        weight_standalone_kg=pub(3.95, "SPEC"),
    ),
    measured=dict(
        top_edge_above_foot_mm=photo(28.46, "REAR+FR+FL+RL", "joint fit", 0.3),
        wall_starts_above_desk_mm=WALLZ,
        body_bottom_above_desk_mm=RIM,
        bottom_plate_above_desk_mm=FOOT,
        top_crown_mm=photo(
            0.25,
            "JOINT",
            "the face stands a little higher in the middle and falls about 0.5 at the left and right edge: build it flat",
            0.25,
        ),
    ),
    feet=dict(count=4, dia_mm=40, diameter_mm=40, centres_mm=[[34.5, 34.2], [346.0, 34.1], [34.5, 283.6], [346.1, 283.5]]),
    engine=dict(
        body_color=CASE,
        face_color=CASE,
        top_color=FACE,
        legend_color=LIT,
        legend_dim_color=DIM,
        top_roughness=0.62,
        top_metalness=0.0,
        body_roughness=0.62,
        edge_round_mm=0.3,
    ),
    note="One piece: there is no seam between the top face and the four walls. Front, left and right wall are plain.",
)
P.materials = [
    dict(
        part="case: top face and walls",
        material="plastic",
        finish="fine matt, soft to the touch, not rubber",
        color=FACE,
        c="3p",
        src="REC",
        note='REC: "the faceplate is now plastic versus the metal faceplate on the Push 2"; FORUMQ: feels like high-quality ABS, not rubberised',
    ),
    dict(part="bottom plate", material="metal (type not found)", finish="matt black", color="#1e2424", src="IFIXIT"),
    dict(
        part="keys",
        material="rubber-like, one slab for each group",
        finish="same colour and grain as the case",
        color=KEYC,
        src="CLOSEL",
    ),
    dict(part="pads", material="white translucent silicone (est)", finish="matt", color="#f2f6f9", src="OFF"),
    dict(part="knobs", material="plastic (est)", finish="satin black, plain, no pointer", color=KNOBC, src="S_ANGLE"),
    dict(
        part="display window",
        material="clear window over the panel, black border (glass or plastic not found)",
        finish="gloss",
        color="#0b0d11",
        src="OFF",
    ),
]
P.specs = dict(
    pads="64 pads, each with an XY sensor, RGB light (SPEC)",
    display="960 x 160 pixels (DISPDOC)",
    touch_strip="31 lights (STRIPDOC)",
    encoders="8 without click, tempo with 18 clicks a turn (ENCDOC), volume and tempo can be pressed",
    audio="2 balanced inputs, 2 balanced outputs, headphones; ADAT adds 8 in and 8 out",
    power="20 V 3 A, supply included; the controller also runs from USB",
    temperature="up to 40 degrees C (FAQ)",
    weight_kg=dict(controller=3.1, standalone=3.95),
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("Out 1 and 2, 6.35 mm balanced", 2),
        ("In 1 and 2, 6.35 mm balanced", 2),
        ("ADAT Out and In, optical", 2),
        ("MIDI Out and In, 3.5 mm TRS type A", 2),
        ("USB-A for controllers", 1),
        ("DC 20 V 3 A", 1),
        ("USB-C to the computer", 1),
        ("Pedal 1 and 2, 6.35 mm (pedal or CV)", 2),
        ("headphones, 6.35 mm", 1),
        ("power button", 1),
    )
]

# ---- helpers: crops of the reference pictures --------------------------------------------------------------------------------
CAMS = {
    k: json.load(open(f"{RAW}/work/cam-{f}.json"))
    for k, f in dict(
        TOP="top",
        FR="front-right",
        FL="front-left",
        RL="rear-left",
        FRONTHI="front-high",
        REARHI="rear-high",
        CLOSEL="close-left",
        CLOSER="close-right",
    ).items()
}


def px(key, x, y, z):
    c = CAMS[key]
    b = [x - hw - c["camera_position_mm"][0], hd - y - c["camera_position_mm"][1], z - c["camera_position_mm"][2]]
    q = [sum(r[i] * b[i] for i in range(3)) for r in c["rotation"]]
    return c["focal_px"] * q[0] / q[2] + c["centre_px"][0], c["focal_px"] * q[1] / q[2] + c["centre_px"][1]


def crop(key, x0, y0, x1, y1, z0=29.0, z1=29.5, pad=5):
    """pixels of a box (mm) in a solved photo or a sharp top"""
    if key.startswith("SHOP"):
        f, p = [1600, 1400], [(293 + x * 2.668, 265 + y * 2.668) for x in (x0, x1) for y in (y0, y1)]
    else:
        f, p = CAMS[key]["frame"], [px(key, x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    a, b, c, d = min(q[0] for q in p) - pad, min(q[1] for q in p) - pad, max(q[0] for q in p) + pad, max(q[1] for q in p) + pad
    a, b, c, d = max(0, a), max(0, b), min(f[0], c), min(f[1], d)
    return [a, b, c, d] if c - a > 6 and d - b > 6 else None


rcrop = lambda x0, z0, x1, z1, pad=6: [
    19.2 + (380 - x1) * 2.0116 - pad,
    44.7 + (29 - z1) * 2.0116 - pad,
    19.2 + (380 - x0) * 2.0116 + pad,
    44.7 + (29 - z0) * 2.0116 + pad,
]
scrop = lambda x0, z0, x1, z1, pad=6: [
    5.2 + (380 - x1) * 2.0752 - pad,
    37.3 + (29 - z1) * 2.0752 - pad,
    5.2 + (380 - x0) * 2.0752 + pad,
    37.3 + (29 - z0) * 2.0752 + pad,
]
bcrop = lambda x0, y0, x1, y1, pad=6: [
    max(0, 14.8 + (380 - x1) * 1.808 - pad),
    max(0, 13.8 + y0 * 1.8 - pad),
    14.8 + (380 - x0) * 1.808 + pad,
    13.8 + y1 * 1.8 + pad,
]


def seen(shows, r, *keys, z1=29.5, more=()):
    """references to a place on the top face in several pictures, each with its crop"""
    out = []
    for k in keys:
        q = crop(k, *r, z1=z1)
        out.append((k, shows, q) if q else (k, shows))
    return out + list(more)


# ---- chassis pieces ----------------------------------------------------------------------------------------------------------
arc = [[2.4 - 2.4 * math.cos(math.radians(a)), 9.4 - 2.4 * math.sin(math.radians(a))] for a in range(0, 91, 15)]
pts = [[0, HF - COVER]] + arc + [[380 - x, z] for x, z in reversed(arc)] + [[380, HF - COVER]]
P.part(
    "case_shell",
    "Case, walls",
    "chassis",
    dict(w=W, d=D, h=H - RIM),
    dims=dict(
        edge_corner_r=J(2.0, "vertical edges", 0.7),
        top_edge_r=est(0.3, "looks sharp in every picture, less than 0.5", 0.2),
        lower_edge_r=photo(2.4, "REAR+FR+FL", "rounding below the wall", 0.4),
        wall_h=H - WALLZ,
        wall_thickness=est(2.5, "usual moulded wall, hidden", 1),
        lower_edge_z=RIM,
    ),
    profile=dict(
        kind="outline_xz",
        what="outline of the case seen from the front, pulled along the depth; the front and rear wall have the same rounding below; heights from the desk",
        pts=[[round(a, 2), round(b, 2)] for a, b in pts],
        c="photo",
        src="REAR+FR+FL",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="plastic (REC: plastic faceplate; the walls are the same piece)",
    colour=CASE,
    finish="fine matt grain, soft to the touch, no gloss",
    detail=[
        "Straight upright walls 19.6 mm high; below them the edge rounds in with a 2.4 mm radius and ends 7.0 mm above the desk.",
        "The top edge is sharp all round, the four upright edges have about 2 mm radius.",
        "Front, left and right wall carry nothing: no print, no screw, no socket.",
        "Walls and top face are one moulding without a seam. The packet splits them only so that the openings can be cut into a flat plate.",
    ],
    refs=[
        ("FR", "front and right wall, lower rounding", crop("FR", 0, 0, 380, 316, 0, 29)),
        ("FL", "front and left wall", crop("FL", 0, 0, 380, 316, 0, 29)),
        ("RL", "rear and left wall", crop("RL", 0, 0, 380, 316, 0, 29)),
        ("REC", "says the faceplate is plastic"),
    ],
    build=[
        "Extrude the outline 316.55 mm along the depth and round the lower front and rear edges with the same 2.4 mm radius.",
        "Round the four upright edges 2 mm.",
        "Join it with the top face: no seam may show.",
    ],
    unknown=["wall thickness", "kind of plastic", "ribs inside"],
)
P.part(
    "top_cover",
    "Top face of the case",
    "plate",
    dict(w=W, d=D, h=est(COVER, "usual moulded wall, hidden", 0.8)),
    look=dict(type="plate"),
    material="plastic (REC)",
    colour=FACE,
    finish="fine matt grain, soft to the touch",
    detail=[
        "No printing on the face itself: every word and icon sits on a key and shines through it.",
        "The openings follow the keys with a gap of 0.35 mm all round.",
        "The colour of the keys is the same as the face.",
    ],
    refs=[
        ("TOP", "whole face, straight from above"),
        ("SHOP4", "whole face at 2.67 px per mm", [285, 257, 1315, 1118]),
        ("OFF", "face with the lights off"),
    ],
    build=["Flat plate, cut every opening (assembly.json gives them), 0.2 to 0.3 mm edge radius.", "Merge with the walls."],
    unknown=["thickness"],
)
P.part(
    "bottom_plate",
    "Back plate",
    "plate",
    dict(
        w=B_(376.2, "seam line on both sides"),
        d=B_(312.75, "seam line front and rear"),
        h=est(1.5, "sheet metal, edge not visible", 0.5),
    ),
    dims=dict(corner_r=est(2.0, "follows the case", 1), seam_from_side=B_(1.9, "dark line", 0.4)),
    look=dict(type="plate"),
    material="metal (IFIXIT, MSLINN: metal back plate)",
    colour="#1e2424",
    finish="matt black, fine grain",
    detail=[
        "Flat plate let into the case from below, dark seam line about 1.9 mm in from the walls.",
        "11 outer screws, 3 smaller middle screws, 5 round plugs in the holes for the heat sink.",
        "A lifting hole lies under the foot at the far left (UPG).",
        "White safety print along the front edge, a white sticker and a black label; a sunk maker mark in the middle (left blank here).",
    ],
    refs=[
        ("BOTTOM", "whole plate, straight from below"),
        ("UPG", "clips: screws out, plugs, lifter, plate off"),
        ("IFIXIT", "plate off, step photos"),
        ("MSLINN", "plate and screws of a standalone unit"),
    ],
    build=[
        "Flat plate with 2 mm corners, 0.2 mm edge radius, set 0.75 mm below the lower case edge.",
        "Counterbore the 14 screw holes and the 5 plug holes.",
    ],
    unknown=["metal and thickness", "shape of its inner side"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=B_(40.0, "outer edge, four feet", 0.5), h=FOOT),
    dims=dict(edge_r=B_(1.4, "dark ring at the edge", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [18.6, 0], [19.6, 0.4], [20, 1.4], [20, 6.25], [0, 6.25]],
        base="desk",
        c="photo",
        src="BOTTOM+REAR",
        tol=0.5,
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#202526",
    finish="matt",
    detail=["Large flat disc with a small round edge."],
    refs=[
        ("BOTTOM", "four feet from below", bcrop(14, 14, 55, 55)),
        ("REAR", "feet under the rear wall", [60, 40, 780, 108]),
        ("UPG", "foot at the far left covers the lifting hole"),
    ],
    build=["Revolve the outline."],
    unknown=["how it is fixed (glued or in a recess)"],
)
SCREW = "FORUMS gives M2.5 x 6 (first post) and later M3 x 20 for the outer screws, M2 x 4 for the middle ones: not settled"
P.part(
    "screw_outer",
    "Screw of the back plate, outer",
    "screw",
    dict(dia=B_(6.7, "head, 11 of them", 0.3), h=est(1.6, "usual flat head", 0.5)),
    dims=dict(cross_w=B_(3.3, "arms of the cross", 0.4), gap_ring_w=B_(0.5, "dark ring round the head", 0.2)),
    look=dict(type="screw"),
    material="steel (est)",
    colour="#272a2c",
    finish="black, flat head, cross recess",
    detail=["The head sits level with the plate in a round recess; a dark ring shows round it."],
    refs=[
        ("BOTTOM", "eleven screws along the edge", bcrop(180, 0, 198, 12)),
        ("UPG", "clip: outer screws"),
        ("FORUMS", "thread sizes, not settled"),
    ],
    build=["Flat disc with a cross recess about 1 mm deep, level with the plate."],
    unknown=["thread: " + SCREW, "depth of the recess"],
)
P.part(
    "screw_middle",
    "Screw of the back plate, middle",
    "screw",
    dict(dia=B_(6.1, "head, 3 of them", 0.3), h=est(1.4, "usual flat head", 0.5)),
    dims=dict(cross_w=B_(3.0, "arms of the cross", 0.5)),
    look=dict(type="screw"),
    material="steel (est)",
    colour="#0e0f11",
    finish="deep black, shiny recess",
    detail=["Smaller and blacker than the outer screws."],
    refs=[
        ("BOTTOM", "three screws across the middle", bcrop(125, 212, 254, 225)),
        ("UPG", 'clip: "three smaller screws" in the middle'),
        ("FORUMS", "M2 x 4"),
    ],
    build=["Flat disc with a cross recess."],
    unknown=["thread: " + SCREW],
)
P.part(
    "hole_plug",
    "Plug in a heat sink hole",
    "other",
    dict(
        dia=B_(6.0, "outer edge, 5 of them", 0.4),
        h=photo(0.9, "REAR+BOTTOM", "one plug shows under the rear wall as a small bump; shadow at the rim", 0.3),
    ),
    dims=dict(top_bevel=est(0.3, "soft edge", 0.2)),
    look=dict(type="plug"),
    material="rubber or plastic (est)",
    colour="#212526",
    finish="matt, colour of the plate",
    detail=["Controller version only: the heat sink of the standalone version uses these holes."],
    refs=[
        ("BOTTOM", "five plain discs", bcrop(280, 12, 293, 25)),
        ("UPG", "clip: the five hole covers come out"),
        ("KIT2", "the heat sink has its holes at the same five places"),
    ],
    build=["Flat disc with a soft edge."],
)
P.part(
    "serial_sticker",
    "White sticker with serial number",
    "label",
    dict(w=B_(48.4), d=B_(13.1), h=est(0.1, "paper sticker", 0.05)),
    look=dict(type="label"),
    material="paper or film (est)",
    colour="#dfe4e7",
    finish="matt white, black print",
    printed=["bar code x 171 to 205, y 293.4 to 297.2", "two lines of small text (serial number, code): use made-up characters"],
    refs=[
        ("BOTTOM", "white sticker near the front edge", bcrop(163, 289, 216, 306)),
        ("FAQ", "the serial number is on the bottom"),
    ],
    build=["Thin rectangle with a bar code and two text lines."],
)
P.part(
    "origin_label",
    "Black label",
    "label",
    dict(w=B_(35.0), d=B_(6.5), h=est(0.1, "film label", 0.05)),
    look=dict(type="label"),
    material="film (est)",
    colour="#2a2d2f",
    finish="satin black, white print",
    printed=['"Assembled in China", x 185.5 to 198.7, y 308.0 to 309.6'],
    refs=[
        ("BOTTOM", "black label under the white sticker", bcrop(172, 304, 212, 314)),
        (dict(url=TH, shows="product page of the photo")),
    ],
    build=["Thin rectangle with one line of white text."],
)

# ---- top: pads -----------------------------------------------------------------------------------------------------------------
cx, yj = [188.87 + 29.03 * (i - 3.5) for i in range(8)], [217.98 + 21.81 * (j - 3.5) for j in range(8)]
PADR = (73.42, 131.39, 304.32, 304.57)
P.part(
    "pad_sheet",
    "Pad sheet, floor of the grooves",
    "other",
    dict(
        w=JS(230.9, "outer edge of the 64 pads"),
        d=JS(173.18, "outer edge of the 64 pads"),
        h=est(2.0, "as thick as the face; only its top shows", 1),
    ),
    dims=dict(
        opening_w=est(231.6, "0.35 gap on each side, as at the keys", 0.4),
        opening_d=est(173.9, "0.35 gap on each side, as at the keys", 0.4),
        opening_corner_r=est(0.8, "corner of the field looks almost square", 0.4),
        pitch_x=JS(29.03, "mean of 7", 0.02),
        pitch_y=JS(21.81, "mean of 7", 0.02),
        groove_w_x=JS(1.35, "between two columns", 0.15),
        groove_w_y=JS(1.29, "between two rows", 0.15),
    ),
    look=dict(type="label", style="white sheet under the pads"),
    material="white translucent silicone (est)",
    colour="#dfe3e6",
    finish="matt",
    detail=[
        "All 64 pads look like one white sheet: the floor of the grooves is the same material, a little greyer.",
        "The groove floor lies about level with the case face.",
        "Tiny dark dots show where the grooves meet the case edge.",
    ],
    light=dict(legend_colour="#f6f8fa", where="the grooves pick up a little light of the pads"),
    refs=seen("grooves between the pads", (117, 153, 175, 196), "SHOP2", "TOP", "CLOSEL")
    + [("OFF", "white sheet with the lights off", [330, 260, 700, 520])],
    build=["One sheet, top level with the case face; the pads grow out of it."],
    unknown=["whether the sheet is glued or held by the case", "thickness"],
)
P.part(
    "pad",
    "Pad",
    "pad",
    dict(
        w=JS(27.68, "pitch minus groove"),
        d=JS(20.52, "pitch minus groove"),
        h=J(0.75, "height sweep in five angled pictures", 0.25),
        corner_r=est(0.5, "corners look almost square in the sharp tops", 0.3),
    ),
    dims=dict(top_bevel=J(0.4, "soft top rim", 0.2)),
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#f2f6f9"),
    material="white translucent silicone (est)",
    colour="#f2f6f9",
    finish="matt, very fine grain",
    detail=[
        "Off: plain white (#f2f6f9), no print, no frame.",
        "On: the whole pad glows in its colour, brightest in the middle, about 25 % darker toward the rim; a little light spills into the grooves.",
        "Firm: it does not visibly sink in.",
    ],
    light=dict(colour="#f6f8fa", where="whole pad from below, brightest in the middle, RGB", off="#f2f6f9"),
    motion=dict(
        kind="press",
        axis="z",
        travel_mm=est(0.3, "pressure pad, no travel to be seen", 0.3),
        senses="velocity, pressure and finger place in x and y (SPEC)",
    ),
    refs=seen("pads with soft rims", (117, 153, 175, 196), "CLOSEL", "SHOP2", "FRONTHI")
    + [
        ("OFF", "white pads with the lights off", [330, 260, 700, 520]),
        ("S_PADS", "pads lit in pink and white", [560, 400, 1430, 910]),
    ],
    build=[
        "Rounded box 27.68 x 20.52 x 0.75 with a 0.4 mm soft top rim.",
        "Emission texture: soft round glow, full in the middle.",
    ],
    unknown=["feel and hardness", "sensor under the pad"],
)

# ---- top: display ------------------------------------------------------------------------------------------------------------------
P.part(
    "display_window",
    "Display window",
    "display",
    dict(
        w=J(231.4, "edge of the window", 0.3),
        d=J(40.8, "edge of the window", 0.3),
        h=J(0.45, "stands above the face in the low views", 0.25),
        corner_r=J(0.65, "window corner", 0.3),
    ),
    dims=dict(
        opening_w=J(232.1, "dark gap 0.35 on each side", 0.3),
        opening_d=J(41.5, "dark gap 0.35 on each side", 0.3),
        opening_corner_r=J(1.0, "case opening", 0.4),
        picture_w=J(231.5, "lit area, 960 pixels", 0.5),
        picture_d=J(38.6, "lit area, 160 pixels", 0.3),
        pixel=J(0.2411, "231.5 / 960", 0.001),
        picture_plane_below_window=J(
            5.3, "the picture slides 2.9 mm against the face in the angled views; corrected for glass", 1.0
        ),
        top_bevel=est(0.2, "sharp edge", 0.1),
    ),
    look=dict(type="display", style="lcd"),
    material="clear window with a black border (glass or plastic not found)",
    colour="#0b0d11",
    finish="gloss black, mirrors the room; #51575a in the flash with the panel off",
    detail=[
        "The window reaches as far as the picture: on the long sides the picture ends 1.1 mm inside the window, at the short ends it fills it.",
        "The picture lies clearly deeper than the window top: seen at an angle it slides under the edge.",
    ],
    light=dict(legend_colour="#ffffff", where="LCD behind the window; draw our own generic screen, never the maker's"),
    refs=seen("display window and its edge", (72, 58, 306, 102), "SHOP4", "TOP", "CLOSEL", "FRONTHI")
    + [("OFF", "window with the panel off", [330, 130, 700, 215]), ("SWEELEE", "screen size 230.4 x 38.4 mm")],
    build=["Window plate 0.45 mm proud in the opening.", "Dark box below it, screen plane 5.3 mm under the window top."],
    unknown=["window material", "exact depth of the panel"],
)

# ---- top: knobs ---------------------------------------------------------------------------------------------------------------------
KH = photo(
    15.5,
    "JOINT+S_REAR+S_ANGLE",
    "nine solved pictures: side edge under the bright rim at 15.25 +- 0.15, rim 0.3; rear pictures 15.1 to 15.65; published 44.5 - 29 = 15.5",
    0.2,
)
shaft = lambda: est(6.0, "hidden under the knob; usual shaft", 1)
P.part(
    "encoder",
    "Display encoder knob",
    "encoder",
    dict(
        dia=photo(12.26, "S_REAR+VF", "foot of the knob", 0.2),
        h=KH,
        top_dia=photo(11.86, "JOINT+S_REAR", "just under the top rim", 0.15),
    ),
    dims=dict(
        top_face_dia=photo(11.45, "SHOPS", "edge of the flat top, seen from above", 0.2),
        top_bevel=photo(0.3, "SHOPS+S_ANGLE", "bright ring round the top", 0.15),
        gap_under=photo(0.5, "VF+S_REAR", "dark line between knob and face", 0.3),
        shaft_dia=shaft(),
        opening_dia=est(8.0, "hole for the shaft, hidden under the knob", 2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3, 0], [3, 0.5], [6.13, 0.5], [5.93, 15.2], [5.7, 15.5], [0, 15.5]],
        base="top face",
        c="photo",
        src="JOINT+S_REAR+VF",
        tol=0.25,
    ),
    look=dict(type="encoder", style="smooth no_pointer", cap_color=KNOBC, body_color="#101214"),
    material="plastic (est)",
    colour="#1c1f21",
    finish="satin black, smooth side, very fine matt flat top (#393e41 to #505457 in the flash), thin bright rim",
    detail=[
        "Plain round knob, no ribs, no pointer, no print.",
        "The side leans in by 0.2 mm from foot to top.",
        "It floats 0.5 mm above the face.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        endless=True,
        steps_per_turn=tp(210, "ENCDOC", "about 210 steps a turn, no clicks", 5),
        touch="senses the finger",
    ),
    mount="pushed on a shaft (not visible)",
    refs=seen("row of eight knobs", (75, 10, 303, 34), "REARHI", "CLOSER", "FRONTHI", z1=44.5)
    + [
        ("VF", "knobs from behind at 4.9 px per mm", [580, 395, 1240, 490]),
        ("S_ANGLE", "knob tops, rims and sides, very sharp", [205, 135, 575, 545]),
    ],
    build=["Revolve the outline.", "Fine matt normal on the flat top, satin side."],
    unknown=["shaft", "material"],
)
P.part(
    "volume_knob",
    "Volume knob",
    "encoder",
    dict(
        dia=J(23.9, "foot", 0.25),
        h=J(10.9, "solved pictures: side edge under the bright rim at 10.58 +- 0.1 (five), rim 0.3", 0.25),
        top_dia=J(23.55, "under the top rim", 0.2),
    ),
    dims=dict(
        top_face_dia=photo(23.25, "SHOPS", "edge of the flat top", 0.2),
        top_bevel=photo(0.3, "SHOPS", "bright ring round the top", 0.15),
        gap_under=J(0.5, "dark line", 0.3),
        shaft_dia=shaft(),
        opening_dia=est(8.0, "hole for the shaft, hidden", 2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[4, 0], [4, 0.5], [11.95, 0.5], [11.78, 10.6], [11.5, 10.9], [0, 10.9]],
        base="top face",
        c="photo",
        src="JOINT",
        tol=0.25,
    ),
    look=dict(type="encoder", style="large smooth no_pointer", cap_color=KNOBC, body_color="#101214"),
    material="plastic (est)",
    colour="#1c1f21",
    finish="satin black, smooth, thin bright rim",
    detail=["Same plain shape as the display encoders, twice as wide.", "No print next to it."],
    motion=dict(
        kind="rotate and press",
        axis="z",
        endless=True,
        push_mm=est(0.5, "usual push switch", 0.3),
        touch="senses the finger",
        note="turns in steps (FORUMQ); MAG says it presses in",
    ),
    refs=seen("volume knob at the left", (8, 67, 34, 94), "CLOSEL", "SHOP2", "RL", z1=40)
    + [("S_PADS", "knob at the rear left", [345, 370, 445, 480])],
    build=["Revolve the outline."],
    unknown=["shaft", "push travel"],
)
P.part(
    "tempo_knob",
    "Tempo and swing knob",
    "encoder",
    dict(
        dia=J(15.7, "foot", 0.25),
        h=J(10.8, "solved pictures: side edge under the bright rim at 10.55 +- 0.15 (eight), rim 0.3", 0.25),
        top_dia=J(15.5, "under the top rim", 0.2),
    ),
    dims=dict(
        top_face_dia=photo(15.35, "SHOPS", "edge of the flat top", 0.2),
        top_bevel=photo(0.3, "SHOPS", "bright ring round the top", 0.15),
        gap_under=J(0.5, "dark line", 0.3),
        shaft_dia=shaft(),
        opening_dia=est(8.0, "hole for the shaft, hidden", 2),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.5, 0], [3.5, 0.5], [7.85, 0.5], [7.75, 10.5], [7.45, 10.8], [0, 10.8]],
        base="top face",
        c="photo",
        src="JOINT",
        tol=0.25,
    ),
    look=dict(type="encoder", style="smooth no_pointer", cap_color=KNOBC, body_color="#101214"),
    material="plastic (est)",
    colour="#1c1f21",
    finish="satin black, smooth, thin bright rim",
    detail=["Plain round knob between the other two sizes."],
    motion=dict(
        kind="rotate and press",
        axis="z",
        endless=True,
        clicks_per_turn=tp(18, "ENCDOC", "detented, 18 steps a turn", 0),
        push_mm=est(0.5, "usual push switch", 0.3),
        touch="senses the finger",
    ),
    refs=seen("tempo knob above the Tap Tempo key", (12, 131, 31, 150), "CLOSEL", "SHOP2", "FL", z1=40)
    + [("S_PADS", "knob over the left keys", [368, 480, 432, 565])],
    build=["Revolve the outline."],
    unknown=["shaft", "push travel"],
)
P.part(
    "jog_wheel",
    "Jog wheel",
    "encoder",
    dict(
        dia=J(40.4, "foot", 0.3),
        h=J(11.35, "solved pictures: side edge under the bright rim at 11.07 +- 0.2 (six), rim 0.3", 0.25),
        top_dia=J(40.2, "under the top rim", 0.2),
    ),
    dims=dict(
        top_face_dia=photo(39.9, "SHOPS", "edge of the flat top", 0.2),
        top_bevel=photo(0.3, "SHOPS+S_ANGLE", "thin bright ring round the top", 0.15),
        gap_under=J(0.5, "dark line", 0.3),
        shaft_dia=est(12.0, "hidden; needs a stiff centre because it also tips left and right", 5),
        opening_dia=est(16.0, "hole for the centre, hidden under the wheel", 6),
    ),
    profile=dict(
        kind="revolve",
        rz=[[6, 0], [6, 0.5], [20.2, 0.5], [20.1, 11.05], [19.8, 11.35], [0, 11.35]],
        base="top face",
        c="photo",
        src="JOINT",
        tol=0.25,
    ),
    look=dict(type="encoder", style="large smooth no_pointer", cap_color=KNOBC, body_color="#101214"),
    material="plastic cap (est)",
    colour="#1c1f21",
    finish="satin black, flat top with a very fine grain, thin bright rim",
    detail=["Large plain disc, no finger dent, no print.", "The cap is pushed on, very tight (FORUMJ)."],
    motion=dict(
        kind="rotate, press, tip left and right",
        axis="z",
        endless=True,
        push_mm=est(0.7, "usual push switch", 0.4),
        tip_deg=est(1.5, "it clicks when pushed to the left or right; angle not found", 1),
        touch="senses the finger",
        note="turns in steps",
    ),
    refs=seen("jog wheel at the right", (331, 58, 375, 103), "CLOSER", "SHOP2", "FR", z1=41)
    + [
        ("S_ANGLE", "wheel from the rear right, very sharp", [450, 655, 595, 785]),
        ("FORUMJ", "cap is pushed on"),
        ("JOGPRINT", "wheel under a printed cover"),
    ],
    build=["Revolve the outline."],
    unknown=["shaft and tip angle", "number of clicks a turn"],
)

# ---- top: touch strip -----------------------------------------------------------------------------------------------------------------
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(
        w=JS(19.3, "gap line minus the gap"),
        d=JS(172.4, "gap line minus the gap"),
        h=J(0.45, "as the keys beside it", 0.2),
        corner_r=J(1.0, "corner", 0.4),
    ),
    dims=dict(
        opening_w=JS(20.0),
        opening_d=JS(173.1),
        opening_corner_r=J(1.35, "case opening", 0.4),
        top_bevel=est(0.25, "soft rim", 0.15),
        rib_w=JS(1.4, "raised line between touch area and light band", 0.3),
        rib_h=est(0.3, "throws a thin shadow, as the ribs on the keys", 0.2),
        rib_len=JS(163.1, "y 136.3 to 299.4", 0.6),
        touch_area_w=JS(14.5, "left of the rib", 0.4),
    ),
    look=dict(type="touch_strip", cap_color="#26292b"),
    material="rubber-like slab (est)",
    colour="#26292b",
    finish="matt, a little darker and smoother than the keys",
    detail=[
        "One long slab. The finger slides on the wide left part; a raised line runs along its right side.",
        "Right of the line is a narrow band with 31 lights behind it; one or a few shine as white dots about 1.4 mm wide.",
        "On the maker's four straight-down pictures (an earlier unit) the lit dot sits on the raised line instead, at x 58.9.",
    ],
    light=dict(legend_colour="#ffffff", where="31 dots in the band right of the rib; nothing to see when off"),
    motion=dict(kind="touch"),
    refs=seen("strip with rib and lit dot", (43, 130, 64, 306), "SHOP4", "CLOSEL", "TOP", "FL")
    + [("S_PADS", "whole strip, rib and lit dot", [445, 470, 735, 920]), ("STRIPDOC", "31 lights, light 0 at the player's end")],
    build=["Rounded slab, add the rib, 31 small emissive dots."],
    unknown=["whether the dots shine through the slab or a slot"],
)

# ---- top: keys --------------------------------------------------------------------------------------------------------------------------
GAP = 0.35
KEYNOTE = [
    "Off: the words are almost invisible (#44484b on #34383a); they shine white when the key is ready.",
    "Same colour and grain as the case, so only the thin gap and the rim light show the key.",
]


def slab(id, name, w, d, h, r, refs, build=(), detail=(), light=None, tol=0.2, **dims):
    """a key slab: w and d are the gap line; the key is 0.35 smaller, the opening 0.35 larger"""
    P.part(
        id,
        name,
        "button",
        dict(
            w=JS(w - GAP, "gap line minus half the gap on each side", tol),
            d=JS(d - GAP, "gap line minus half the gap on each side", tol),
            h=J(h, "height sweep on the angled pictures", 0.2),
            corner_r=J(1.0, "corner of the slab", 0.4),
        ),
        dims=dict(
            opening_w=JS(w + GAP, "gap line plus half the gap on each side", tol),
            opening_d=JS(d + GAP, "gap line plus half the gap on each side", tol),
            opening_corner_r=J(1.35, "corner of the opening", 0.4),
            top_bevel=est(0.2, "bright rim line in the angled light", 0.1),
            **dims,
        ),
        look=dict(type="button", style="rubber slab", cap_color=KEYC),
        material="rubber-like (est)",
        colour=KEYC,
        finish="matt, same grain as the case",
        detail=list(detail) + KEYNOTE,
        light=light or dict(legend_colour=LIT, where="only the words and icons shine, from below", off=OFFC),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "short, firm click (SOS: keys firmer than before)", 0.3)),
        refs=refs,
        build=["Rounded slab with a 0.2 mm soft rim, standing in its opening with a 0.35 mm gap."] + list(build),
        unknown=["hardness and travel"],
    )


RIB = dict(
    rib_w=JS(1.25, "raised line, 1.1 to 1.4", 0.25),
    rib_h=est(0.3, "throws a thin shadow in low light; not measurable at this picture size", 0.2),
)
two = [("SOS", "says that raised ridges part the keys")]
slab(
    "key_display",
    "Display key",
    25.7,
    12.18,
    0.45,
    1,
    seen("keys above and below the display", (74, 35, 130, 50), "SHOP2", "TOP", "CLOSEL")
    + [("S_ANGLE", "keys with lit and dark bars", [190, 190, 560, 600])],
    ["Emissive bar 20.3 x 1.15 mm with round ends."],
    [
        "One light bar on each key: at the rear row it lies 2.8 mm to the player's side of the middle, at the front row 2.9 mm to the rear, so it always points at the display."
    ],
    light=dict(legend_colour="#ffffff", where="the bar, in any colour, fading to its ends", off="#717475"),
)
slab(
    "key_square",
    "Square key",
    12.3,
    12.35,
    0.35,
    1,
    seen("small square keys", (314, 59, 327, 124), "CLOSER", "SHOP2", "TOP")
    + [("S_ANGLE", "plus, swap and dash key", [345, 580, 530, 760])],
)
slab(
    "key_scene",
    "Scene key",
    12.27,
    18.68,
    0.5,
    1,
    seen("column of eight keys right of the pads", (314, 131, 327, 305), "CLOSER", "SHOP2", "TOP")
    + [("S_ANGLE", "fractions and triangles", [0, 740, 360, 1000])],
    detail=["Words and triangle glow only dimly when the key has nothing to do; white, green or another colour when it has."],
    light=dict(legend_colour=DIM, where="fraction and triangle, dim white; bright white, green or red in use", off=OFFC),
)
slab(
    "key_strip",
    "Strip of four keys",
    56.28,
    12.3,
    0.4,
    1,
    seen("strip of four keys", (7, 36, 64, 49), "CLOSEL", "SHOP2", "TOP")
    + seen("strip at the rear right", (313, 36, 371, 49), "CLOSER")
    + two
    + [("S_ANGLE", "strip with three ribs, very sharp", [530, 590, 720, 725])],
    ["Three raised ribs across, 7.9 mm long."],
    ["One slab with four switches: raised lines at 14, 27.9 and 41.8 mm part them."],
    rib_len=JS(7.9, "y 38.5 to 46.4", 0.4),
    **RIB,
)
slab(
    "key_tap",
    "Key block: Tap Tempo, Metronome, Quantize",
    27.42,
    40.77,
    0.45,
    1,
    seen("block of three keys", (7, 153, 35, 195), "CLOSEL", "SHOP4", "TOP", "FL") + two,
    ["Two ribs across, 22.4 mm long."],
    ["One slab with three switches."],
    rib_len=JS(22.4, "x 9.6 to 32", 0.5),
    **RIB,
)
slab(
    "key_fixed",
    "Key block: Fixed Length, Automate",
    27.42,
    21.88,
    0.45,
    1,
    seen("block of two keys", (7, 206, 35, 230), "CLOSEL", "SHOP4", "TOP", "FL") + two,
    ["One rib across."],
    ["One slab with two switches."],
    rib_len=JS(22.4, "x 9.6 to 32", 0.5),
    **RIB,
)
slab(
    "key_new",
    "Key block: New, Capture, Record",
    27.42,
    40.71,
    0.45,
    1,
    seen("block of three keys", (7, 241, 35, 283), "CLOSEL", "SHOP4", "TOP", "FL") + two,
    ["Two ribs across."],
    ["One slab with three switches."],
    rib_len=JS(22.4, "x 9.6 to 32", 0.5),
    **RIB,
)
slab(
    "key_play",
    "Play key",
    27.42,
    19.05,
    0.45,
    1,
    seen("Play key", (7, 284, 35, 305), "CLOSEL", "SHOP4", "TOP", "FL"),
    light=dict(legend_colour=GREEN, where="triangle: green while it plays, white when stopped", off="#696d6e"),
)
slab(
    "key_dpad",
    "Direction pad",
    39.15,
    39.15,
    0.5,
    1,
    seen("direction pad", (333, 111, 373, 152), "CLOSER", "SHOP2", "TOP")
    + [("S_ANGLE", "square ring and four arrows", [318, 745, 486, 895])],
    ["Raised square ring in the middle, 14.2 x 14.2 mm outside, 1.3 mm wide.", "White dot 0.85 mm in its centre."],
    [
        "One slab with five switches: four sides and the middle.",
        "The middle field lies level with the slab; only the ring stands up.",
    ],
    ring_outer=JS(14.2, "x 346.0 to 360.2, y 124.4 to 138.6", 0.3),
    ring_inner=JS(11.5, "x 347.4 to 358.9", 0.3),
    ring_h=est(0.3, "as the ribs", 0.2),
)
slab(
    "key_note",
    "Key block: Note, Session, Scale, Layout",
    39.22,
    31.16,
    0.45,
    1,
    seen("block of four keys", (333, 153, 373, 186), "CLOSER", "SHOP2", "TOP")
    + two
    + [("S_ANGLE", "block with its cross of ribs", [235, 825, 380, 955])],
    ["Cross of four ribs that do not meet in the middle."],
    ["One slab with four switches."],
    **RIB,
)
slab(
    "key_repeat",
    "Key block: Repeat, Accent",
    39.22,
    18.80,
    0.45,
    1,
    seen("block of two keys", (333, 197, 373, 217), "CLOSER", "SHOP2", "TOP")
    + two
    + [("S_ANGLE", "block with one rib", [155, 890, 275, 1010])],
    ["One upright rib, 14.1 mm long."],
    ["One slab with two switches."],
    rib_len=JS(14.1, "y 200.2 to 214.3", 0.4),
    **RIB,
)
slab(
    "key_loop",
    "Key block: Double Loop, Duplicate, Convert, Delete",
    39.22,
    29.74,
    0.45,
    1,
    seen("block of four keys", (333, 219, 373, 250), "CLOSER", "SHOP2", "TOP")
    + two
    + [("S_ANGLE", "block with its cross of ribs", [70, 930, 220, 1065])],
    ["Cross of four ribs."],
    ["One slab with four switches."],
    **RIB,
)
slab(
    "key_octave",
    "Key block: Octave and Page",
    39.25,
    39.15,
    0.45,
    1,
    seen("block of four keys with diagonal ribs", (333, 251, 373, 292), "CLOSER", "SHOP2", "TOP") + two,
    ["Four diagonal ribs from the corners toward the middle, 21 mm long."],
    ["One slab with four switches in triangles: rear, left, right, front."],
    rib_len=JS(21.2, "corner to corner of the rib", 0.8),
    **RIB,
)
slab(
    "key_shift",
    "Key block: Shift, Select",
    39.22,
    9.47,
    0.45,
    1,
    seen("block of two keys", (333, 293, 373, 305), "CLOSER", "SHOP2", "TOP") + two,
    ["One short upright rib, 4.6 mm long."],
    ["One slab with two switches."],
    rib_len=JS(4.6, "y 296.7 to 301.3", 0.4),
    **RIB,
)

# ---- rear: sockets ---------------------------------------------------------------------------------------------------------------------
rr = lambda x, z, w, h, k="rear wall": [
    ("REAR", k, rcrop(x - w / 2, z - h / 2, x + w / 2, z + h / 2)),
    ("S_REAR", k + ", standalone version", scrop(x - w / 2, z - h / 2, x + w / 2, z + h / 2)),
]
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(
        dia=RR(8.9, "face of the bush"),
        recess_dia=RR(9.3, "opening in the wall"),
        hole_dia=RR(6.8, "hole; a 6.35 mm plug fits"),
        recess=est(0.3, "the face looks level with the wall in the angled pictures", 0.4),
    ),
    look=dict(type="socket", style="jack_6_35 black"),
    material="black plastic bush",
    colour="#292f2f",
    finish="satin; hole #0e1314",
    standard="jack_6_35_thread_rean_nrj6hf",
    detail=[
        "Plain black ring level with the wall, no nut and no metal ring.",
        "The standard part is only the same family; its maker is not known.",
    ],
    refs=rr(347.95, 20.85, 40, 12, "four jacks at the player's right")
    + [("SOS", "picture of the back panel"), ("VF", "plug in the In 1 jack", [330, 500, 440, 580])],
    build=["Ring 8.9 mm outside, 6.8 mm inside, level with the wall, in a 9.3 mm opening; dark hole 20 mm deep."],
    unknown=["maker of the socket"],
)
P.part(
    "optical_socket",
    "Optical ADAT socket",
    "socket",
    dict(
        w=photo(9.1, "VF", "face of the socket", 0.2),
        hgt=photo(8.6, "VF", "face of the socket", 0.2),
        recess=est(0.4, "bright side walls of the opening show", 0.3),
    ),
    dims=dict(
        opening_in_wall_w=photo(10.3, "VF", "opening", 0.25),
        opening_in_wall_h=photo(9.3, "VF", "opening", 0.25),
        door_w=photo(7.35, "VF", "flap, straight sides", 0.2),
        door_h=photo(7.7, "VF", "flap", 0.2),
        door_bottom_w=photo(4.1, "VF", "flap, lower edge between the two slants", 0.3),
        door_slant_starts=photo(5.0, "VF", "below its top edge", 0.3),
        slot_w=photo(3.0, "VF", "step in the middle of the flap", 0.3),
    ),
    look=dict(type="socket", style="toslink"),
    material="black plastic",
    colour="#3a3f41",
    finish="satin; the opening edges catch light",
    light=dict(legend_colour="#ff3030", where="red light leaks round the flap of the Out socket when it is on"),
    detail=[
        "Square socket with a spring flap: straight sides, two slanted lower corners.",
        "It sits in a slightly larger square opening.",
    ],
    refs=[("VF", "both sockets at 4.9 px per mm", [650, 495, 860, 555])]
    + rr(261.5, 21.05, 42, 12, "two optical sockets")
    + [("SOS", "picture of the back panel")],
    build=[
        "Square socket face in a square opening.",
        "Flap as an outline: 7.35 wide, 7.7 high, both lower corners cut.",
        "Step 3.0 mm wide in the middle of the flap.",
    ],
    unknown=["maker of the socket"],
)
P.part(
    "jack_35",
    "3.5 mm MIDI jack",
    "socket",
    dict(
        dia=photo(5.5, "VF+REAR", "metal ring", 0.2),
        recess_dia=photo(6.3, "VF", "dark gap round the ring", 0.2),
        hole_dia=photo(3.86, "VF", "hole", 0.2),
        recess=est(0.1, "level with the wall", 0.3),
    ),
    look=dict(type="socket", style="jack_3_5"),
    material="nickel ring",
    colour="#848889",
    finish="bright metal ring",
    standard="jack_3_5_plain_samesky_sj1_353",
    detail=["Bright ring level with the wall in a slightly larger hole."],
    refs=[("VF", "MIDI Out ring at 4.9 px per mm", [945, 500, 990, 548])]
    + rr(218.18, 21.3, 12, 12, "MIDI jack")
    + [("SOS", "picture of the back panel")],
    build=["Metal ring 5.5 / 3.86 mm in a 6.3 mm hole."],
    unknown=["maker of the socket"],
)
P.part(
    "usb_a",
    "USB-A socket",
    "socket",
    dict(w=RR(12.1, "opening", 0.4), hgt=RR(5.2, "opening", 0.3), recess=est(0.5, "shell edge just inside the wall", 0.4)),
    look=dict(type="socket", style="usb_a"),
    material="steel shell, black tongue",
    colour="#1a1d1e",
    finish="dark opening, thin metal edge",
    standard="usb_a_receptacle",
    refs=rr(131.28, 19.2, 16, 9, "USB-A socket") + [("SOS", "picture of the back panel")],
    build=["Use the standard opening 12.5 x 5.12 mm with its tongue."],
    unknown=["colour of the tongue"],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=RR(8.15, "opening", 0.3), hgt=RR(2.4, "opening", 0.25), recess=est(0.4, "shell edge just inside the wall", 0.4)),
    look=dict(type="socket", style="usb_c"),
    material="steel shell",
    colour="#1a1d1e",
    finish="dark opening, thin metal edge",
    standard="usb_c_receptacle",
    refs=rr(69.7, 19.15, 12, 7, "USB-C socket") + [("SOS", "picture of the back panel")],
    build=["Use the standard opening 8.34 x 2.56 mm with full round ends."],
)
P.part(
    "dc_in",
    "Power socket",
    "socket",
    dict(
        dia=RR(6.5, "ring", 0.3),
        hole_dia=RR(5.6, "dark opening", 0.3),
        pin_dia=RR(2.0, "bright centre pin", 0.3),
        recess=est(0.3, "level with the wall", 0.4),
    ),
    look=dict(type="socket", style="dc"),
    material="plastic with a steel pin",
    colour="#1a1d1e",
    finish="black, bright pin #e6e7e9",
    standard="dc_jack_pcb_5_5x2_1",
    refs=rr(103.01, 19.6, 10, 10, "power socket") + [("SOS", "picture of the back panel"), ("MANUAL", "DC input, 20 V 3 A")],
    build=["Ring, dark hole and a 2 mm pin."],
    unknown=["2.0 / 2.1 or 2.5 mm pin type: measured 2.0 +- 0.3"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(
        w=RR(5.5, "button", 0.25),
        hgt=RR(11.0, "button", 0.25),
        d=RR(11.0, "the same height again: the factory reads d for every key", 0.25),
        protrude=photo(0.35, "RL+REARHI", "stands out of the wall a little", 0.3),
    ),
    dims=dict(
        corner_r=RR(2.7, "full round ends", 0.2),
        opening_in_wall_w=RR(6.5, "dark gap 0.5 all round", 0.3),
        opening_in_wall_h=RR(12.0, "dark gap 0.5 all round", 0.3),
    ),
    look=dict(type="button", style="pill lit_full"),
    material="translucent plastic (est)",
    colour="#fca527",
    finish="matt; glows orange on the switched-on controller",
    light=dict(colour="#fca527", where="the whole button", off="not seen in any picture"),
    motion=dict(kind="press", travel_mm=est(0.5, "usual push switch", 0.3)),
    refs=rr(7.48, 18.15, 8, 14, "upright pill at the player's left end")
    + [("RL", "button at an angle", crop("RL", 3, -0.5, 12, 0.5, 11, 25)), ("MANUAL", "power button")],
    build=["Upright pill 5.5 x 11 mm, 0.35 mm proud, dark gap round it, orange emission."],
    unknown=["colour when off"],
)

# ---- standalone version: heat sink ----------------------------------------------------------------------------------------------------------
P.part(
    "heat_sink",
    "Heat sink (standalone version only)",
    "other",
    dict(
        w=photo(129.5, "KIT2", "laid to scale on its five holes", 0.6),
        d=photo(289.4, "KIT2", "laid to scale on its five holes", 0.8),
        h=photo(3.3, "KIT1+VF", "fin tips end about 3 mm above the desk in VF; 4 +- 1 in KIT1", 0.8),
    ),
    dims=dict(
        fin_count=photo(42, "KIT2", "counted", 1),
        fin_pitch=photo(3.07, "KIT2", "mean; VF gives 3.05", 0.05),
        hole_dia=photo(4.3, "KIT2", "five holes", 0.4),
        counterbore_dia=photo(6.5, "KIT2", "dark ring", 0.5),
        foot_notch_r=photo(20.7, "KIT2", "two round notches clear the feet at the player's right", 0.5),
        inner_corner_r=photo(24.8, "KIT2", "corners beside the short sides", 1),
        straight_edge_y0=photo(48.7, "KIT2", "long side at x 366.4 starts", 0.8),
        straight_edge_y1=photo(269.1, "KIT2", "and ends", 0.8),
        short_side_x1=photo(331.6, "KIT2", "short sides reach from x 236.9 to here", 1),
    ),
    look=dict(type="heat_sink"),
    material="metal (UPG, SOS: large metal heat sink)",
    colour="#17191b",
    finish="matt black, straight fins from front to rear",
    detail=[
        "Flat plate with 42 thin fins that run from front to rear.",
        "Both corners at the player's right are cut out round the feet.",
        "Held by five screws in the holes that carry plugs on the controller.",
        "It may get hot (FAQ).",
    ],
    refs=[
        ("KIT2", "heat sink straight from above"),
        ("KIT1", "heat sink at an angle"),
        ("UPG", "clips: heat sink film and its five screws"),
        ("VF", "fins under the rear wall", [420, 590, 860, 612]),
    ],
    build=[
        "Extrude the outline 3.3 mm down from the back plate; cut 42 fins, 3.07 mm pitch, front to rear.",
        "Cut two notches with 20.7 mm radius round the feet at x 346.",
        "Five counterbored holes at the plug places.",
    ],
    unknown=["fin height and width", "thickness of its base"],
)

# ==== placement ===============================================================================================================================
P.place("case_shell", "case", hw, hd, 0, note="its outline counts from the desk; the lowest point is 7.0 mm above it")
P.place("top_cover", "cover", hw, hd, HF - COVER, note="same moulding as the walls")
P.place(
    "bottom_plate", "back_plate", B_(190.0, "middle of the seam lines"), B_(158.28, "middle of the seam lines"), FOOT, face=None
)
for i, (x, y) in enumerate(((34.5, 34.2), (346.0, 34.1), (34.5, 283.6), (346.1, 283.5))):
    P.place("foot", "foot_" + ("rear_left", "rear_right", "front_left", "front_right")[i], B_(x), B_(y), 0, parent="back_plate")
for i, (x, y) in enumerate(
    (
        (189.03, 6.04),
        (373.54, 31.82),
        (373.52, 88.73),
        (373.64, 191.66),
        (6.37, 31.53),
        (6.34, 97.78),
        (6.67, 201.21),
        (373.19, 309.95),
        (6.91, 310.01),
        (232.49, 310.28),
        (145.37, 310.29),
    )
):
    P.place(
        "screw_outer",
        f"screw_outer_{i + 1}",
        B_(x),
        B_(y),
        float(FOOT) + 1.55,
        parent="back_plate",
        face="bottom",
        note="z is the level its head starts from; the face ends 0.05 below the plate",
    )
for i, (x, y) in enumerate(((247.29, 218.45), (189.19, 218.49), (130.78, 218.40))):
    P.place(
        "screw_middle",
        f"screw_middle_{i + 1}",
        B_(x),
        B_(y),
        float(FOOT) + 1.35,
        parent="back_plate",
        face="bottom",
        note="z is the level its head starts from; the face ends 0.05 below the plate",
    )
PLUG = ((286.55, 18.60), (356.69, 57.46), (286.60, 158.56), (356.66, 259.42), (286.63, 298.13))
for i, (x, y) in enumerate(PLUG):
    P.place("hole_plug", f"plug_{i + 1}", B_(x), B_(y), FOOT, parent="back_plate", face="bottom", note="controller version only")
P.place("serial_sticker", "serial_sticker", B_(189.7), B_(297.65), FOOT, parent="back_plate", face="bottom")
P.place("origin_label", "origin_label", B_(192.0), B_(308.75), FOOT, parent="back_plate", face="bottom")
P.place(
    "heat_sink",
    "standalone.heat_sink",
    photo(301.65, "KIT2", "its five holes laid on the five plugs", 0.5),
    photo(158.4, "KIT2", "its five holes laid on the five plugs", 0.5),
    FOOT,
    parent="back_plate",
    face="bottom",
    note="standalone version only: leave it out of the controller; it replaces the five plugs",
)

# ---- top controls ------------------------------------------------------------------------------------------------------------------------------
JX = lambda v, tol=0.2: JS(v, "regular layout fitted to the eight photos", tol)
P.put("pad_sheet", "pads.sheet", (JX(188.87), JX(217.98)), "pads", "Pad sheet", z_base=HF - 2.0, inside=True)
for r in range(8):
    for c in range(8):
        P.put(
            "pad",
            f"pad.{r + 1}{c + 1}",
            (JX(cx[c]), JX(yj[7 - r])),
            "pads",
            f"Pad row {r + 1} from the player, column {c + 1}",
            midi_note=36 + 8 * r + c,
        )
P.put(
    "display_window",
    "display",
    (JX(188.78), JX(80.05)),
    "display",
    "Display",
    screen=dict(x=188.95, y=79.4, w=231.5, d=38.6, below_window_top_mm=5.3),
    pixels=[960, 160],
)
for i in range(8):
    P.put(
        "encoder", f"encoder.{i + 1}", (JX(cx[i]), JX(21.5, 0.2)), "display", f"Display encoder {i + 1}", cc=71 + i, touch_note=i
    )
P.put("volume_knob", "volume", (JX(21.05), JX(80.45)), "left", "Volume", cc=79, press_cc=111, touch_note=8)
P.put("tempo_knob", "tempo", (JX(21.15), JX(140.4)), "left", "Tempo and swing", cc=14, press_cc=15, touch_note=10)
P.put(
    "jog_wheel",
    "jog",
    (JX(353.0, 0.25), JX(80.65, 0.25)),
    "right",
    "Jog wheel",
    cc=70,
    press_cc=94,
    left_cc=93,
    right_cc=95,
    touch_note=11,
)
P.put(
    "touch_strip",
    "touch_strip",
    (JX(53.45), JX(218.0)),
    "left",
    "Touch strip",
    touch_note=12,
    sends="pitch bend",
    ribs=[dict(x0=58.35, x1=59.75, y0=136.3, y1=299.4)],
    leds=dict(
        count=31,
        x=61.7,
        y0=299.4,
        pitch=-5.43,
        dia=1.4,
        colors=["#ffffff"],
        lit=[15],
        note="light 0 is nearest the player. The middle light was seen at y 218.0 on the retail unit and the last one at y 136.6 on the maker pictures: 15 steps of 5.43 mm",
    ),
)


def rib(x0, y0, x1, y1):
    return dict(x0=x0, y0=y0, x1=x1, y1=y1)


def zone(id, name, x0, y0, x1, y1, cc, does):
    return dict(id=id, name=name, rect=[x0, y0, x1, y1], cc=cc, does=does)


BAR = "chooses or switches what the display shows next to it"
for i in range(8):
    P.put(
        "key_display",
        f"display_key.upper.{i + 1}",
        (JX(cx[i]), JX(42.35)),
        "display",
        f"Key above the display {i + 1}",
        cc=102 + i,
        does=BAR,
    )
    P.put(
        "key_display",
        f"display_key.lower.{i + 1}",
        (JX(cx[i]), JX(117.95)),
        "display",
        f"Key below the display {i + 1}",
        cc=20 + i,
        does=BAR,
    )
for id, x, y, n, cc, does in (
    ("undo", 57.36, 65.62, "Undo", 119, "takes the last step back; with Shift it repeats it"),
    ("save", 57.36, 94.82, "Save", 82, "saves the set; with Shift a new version"),
    ("add", 320.42, 65.55, "Add", 32, "opens the browser to add a device, clip or track"),
    ("swap", 320.42, 94.85, "Swap", 33, "replaces the chosen device or sample"),
    ("main", 320.42, 117.95, "Main track", 28, "chooses the main track"),
):
    P.put("key_square", id, (JX(x), JX(y)), "left" if x < 190 else "right", n, cc=cc, does=does)
SC = ("1/32t", "1/32", "1/16t", "1/16", "1/8t", "1/8", "1/4t", "1/4")
for i, w_ in enumerate(SC):
    P.put(
        "key_scene",
        f"scene.{i + 1}",
        (JX(320.5), JX(yj[i])),
        "right",
        f"Scene key {i + 1}, repeat rate {w_}",
        cc=43 - i,
        does="starts the row of clips beside it; sets the note repeat rate",
    )
P.put(
    "key_strip",
    "strip.setup",
    (JX(35.44), JX(42.4)),
    "left",
    "Sets, Settings, Help, User",
    ribs=[rib(x - 0.65, 38.5, x + 0.65, 46.4) for x in (21.5, 35.3, 49.3)],
    zones=[
        zone("sets", "Sets", 7.3, 36.25, 21.5, 48.55, 80, "opens the list of saved sets"),
        zone("setup", "Settings", 21.5, 36.25, 35.3, 48.55, 30, "opens status and settings"),
        zone(
            "help",
            "Help",
            35.3,
            36.25,
            49.3,
            48.55,
            81,
            "explains the control that is pressed next (by its name; not in the manual text we read)",
        ),
        zone("user", "User", 49.3, 36.25, 63.58, 48.55, 59, "user mode for own mappings"),
    ],
)
P.put(
    "key_strip",
    "strip.track",
    (JX(35.44), JX(117.95)),
    "left",
    "Lock, Stop Clip, Mute, Solo",
    ribs=[rib(x - 0.65, 113.9, x + 0.65, 121.8) for x in (21.4, 35.3, 49.1)],
    zones=[
        zone("lock", "Lock", 7.3, 111.8, 21.4, 124.1, 83, "keeps Mute, Solo or Stop pressed (by its name)"),
        zone("stop", "Stop Clip", 21.4, 111.8, 35.3, 124.1, 29, "stops the clip of the chosen track"),
        zone("mute", "Mute", 35.3, 111.8, 49.1, 124.1, 60, "mutes the chosen track"),
        zone("solo", "Solo", 49.1, 111.8, 63.58, 124.1, 61, "solos the chosen track"),
    ],
)
P.put(
    "key_strip",
    "strip.view",
    (JX(342.21), JX(42.4)),
    "right",
    "Device, Mix, Clip, Session view",
    ribs=[rib(x - 0.65, 38.5, x + 0.65, 46.5) for x in (328.4, 342.3, 356.2)],
    zones=[
        zone("view.device", "Device", 314.0, 36.25, 328.4, 48.55, 110, "shows the devices of the track"),
        zone("view.mix", "Mix", 328.4, 36.25, 342.3, 48.55, 112, "shows volume, pan and sends"),
        zone("view.clip", "Clip", 342.3, 36.25, 356.2, 48.55, 113, "shows the clip"),
        zone("view.session", "Session view", 356.2, 36.25, 370.3, 48.55, 34, "shows the clips of the session on the display"),
    ],
)
LX = 20.95
LEDGE = (7.24, 34.66)
P.put(
    "key_tap",
    "block.tap",
    (JX(LX), JX(174.37)),
    "left",
    "Tap Tempo, Metronome, Quantize",
    ribs=[rib(9.6, y - 0.6, 32, y + 0.6) for y in (172.3, 183.6)],
    zones=[
        zone("tap_tempo", "Tap Tempo", LEDGE[0], 153.98, LEDGE[1], 172.3, 3, "tap the tempo"),
        zone("metronome", "Metronome", LEDGE[0], 172.3, LEDGE[1], 183.6, 9, "click on and off"),
        zone("quantize", "Quantize", LEDGE[0], 183.6, LEDGE[1], 194.76, 116, "moves notes onto the grid"),
    ],
)
P.put(
    "key_fixed",
    "block.fixed",
    (JX(LX), JX(218.03)),
    "left",
    "Fixed Length, Automate",
    ribs=[rib(9.6, 217.3, 32, 218.5)],
    zones=[
        zone("fixed_length", "Fixed Length", LEDGE[0], 207.09, LEDGE[1], 217.9, 90, "records clips of a set length"),
        zone("automate", "Automate", LEDGE[0], 217.9, LEDGE[1], 228.97, 89, "records knob moves; red while on"),
    ],
)
P.put(
    "key_new",
    "block.new",
    (JX(LX), JX(261.71)),
    "left",
    "New, Capture, Record",
    ribs=[rib(9.6, y - 0.6, 32, y + 0.6) for y in (252.05, 263.45)],
    zones=[
        zone("new", "New", LEDGE[0], 241.35, LEDGE[1], 252.05, 92, "stops the clip so that a new one can be made"),
        zone("capture", "Capture", LEDGE[0], 252.05, LEDGE[1], 263.45, 65, "keeps what was just played"),
        zone("record", "Record", LEDGE[0], 263.45, LEDGE[1], 282.07, 86, "starts recording"),
    ],
)
P.put("key_play", "play", (JX(LX), JX(294.42)), "left", "Play", cc=85, does="starts and stops; green while it plays")
P.put(
    "key_dpad",
    "dpad",
    (JX(353.03), JX(131.41)),
    "right",
    "Direction pad",
    ribs=[
        rib(346.0, 124.4, 360.2, 125.8),
        rib(346.0, 137.2, 360.2, 138.6),
        rib(346.0, 125.8, 347.4, 137.2),
        rib(358.9, 125.8, 360.2, 137.2),
    ],
    zones=[
        zone("dpad.up", "Up", 333.5, 111.8, 372.6, 124.4, 46, "moves the choice up"),
        zone("dpad.left", "Left", 333.5, 124.4, 346, 138.6, 44, "moves the choice left"),
        zone("dpad.centre", "Centre", 347.4, 125.8, 358.9, 137.2, 91, "opens or starts the chosen thing; senses touch (note 13)"),
        zone("dpad.right", "Right", 360.2, 124.4, 372.6, 138.6, 45, "moves the choice right"),
        zone("dpad.down", "Down", 333.5, 138.6, 372.6, 151.0, 47, "moves the choice down"),
    ],
)
P.put(
    "key_note",
    "block.mode",
    (JX(353.05), JX(169.53)),
    "right",
    "Note, Session, Scale, Layout",
    ribs=[
        rib(352.55, 156.4, 353.85, 171.9),
        rib(352.55, 176.3, 353.85, 182.8),
        rib(336, 173.8, 351.1, 175.0),
        rib(355.2, 173.8, 370.8, 175.0),
    ],
    zones=[
        zone("note", "Note", 333.44, 153.95, 353.2, 174.4, 50, "pads play notes"),
        zone("session", "Session", 353.2, 153.95, 372.66, 174.4, 51, "pads start clips"),
        zone("scale", "Scale", 333.44, 174.4, 353.2, 185.1, 58, "chooses the scale"),
        zone("layout", "Layout", 353.2, 174.4, 372.66, 185.1, 31, "changes the pad layout"),
    ],
)
P.put(
    "key_repeat",
    "block.repeat",
    (JX(353.03), JX(206.99)),
    "right",
    "Repeat, Accent",
    ribs=[rib(352.4, 200.2, 353.6, 214.3)],
    zones=[
        zone("repeat", "Repeat", 333.42, 197.59, 353.0, 216.39, 56, "repeats held notes; the scene keys set the rate"),
        zone("accent", "Accent", 353.0, 197.59, 372.64, 216.39, 57, "every note at full force"),
    ],
)
P.put(
    "key_loop",
    "block.edit",
    (JX(353.02), JX(234.24)),
    "right",
    "Double Loop, Duplicate, Convert, Delete",
    ribs=[
        rib(352.4, 222.1, 353.6, 232.3),
        rib(352.4, 236.8, 353.6, 247.1),
        rib(335.9, 234.05, 351.1, 235.25),
        rib(355, 234.05, 370.7, 235.25),
    ],
    zones=[
        zone("double_loop", "Double Loop", 333.41, 219.37, 353.0, 234.65, 117, "doubles the loop with its content"),
        zone("duplicate", "Duplicate", 353.0, 219.37, 372.63, 234.65, 88, "copies the chosen thing"),
        zone("convert", "Convert", 333.41, 234.65, 353.0, 249.11, 35, "turns a clip into another kind"),
        zone("delete", "Delete", 353.0, 234.65, 372.63, 249.11, 118, "deletes the chosen thing"),
    ],
)
DIAG = [
    dict(points=[[336, 254.5], [351, 269.5]]),
    dict(points=[[370, 254.5], [355, 269.5]]),
    dict(points=[[336.5, 288], [351, 273.5]]),
    dict(points=[[370, 288], [355, 273]]),
]
P.put(
    "key_octave",
    "block.octave",
    (JX(352.98), JX(271.6)),
    "right",
    "Octave and Page",
    ribs=[dict(d, w=1.25) for d in DIAG],
    zones=[
        dict(id="octave.up", name="Octave up", points=[[333.4, 252], [372.6, 252], [353, 271.5]], cc=55, does="one octave up"),
        dict(id="page.left", name="Page left", points=[[333.4, 252], [353, 271.5], [333.4, 291.2]], cc=62, does="one page back"),
        dict(id="page.right", name="Page right", points=[[372.6, 252], [353, 271.5], [372.6, 291.2]], cc=63, does="one page on"),
        dict(
            id="octave.down",
            name="Octave down",
            points=[[333.4, 291.2], [353, 271.5], [372.6, 291.2]],
            cc=54,
            does="one octave down",
        ),
    ],
)
P.put(
    "key_shift",
    "block.shift",
    (JX(352.98), JX(298.73)),
    "right",
    "Shift, Select",
    ribs=[rib(352.6, 296.7, 353.8, 301.3)],
    zones=[
        zone("shift", "Shift", 333.37, 294.0, 353.2, 303.47, 49, "held: second function, fine steps"),
        zone("select", "Select", 353.2, 294.0, 372.59, 303.47, 48, "held: chooses without starting"),
    ],
)

# ---- words and icons on the keys ------------------------------------------------------------------------------------------------------------------
# Read size is not true size here: light and blur make small lit marks look 0.2 to 0.3 mm bigger on every side. So each word and icon was drawn, blurred and
# sharpened like the picture and fitted to the raw pixels of the four sharp maker tops (letters 2.10 +- 0.04 mm high in 50 fits); then placed on the retail unit.
LETTER = "SemiBold"


def word(text, x0, x1, y0, y1, on, color=LIT, off=OFFC, cap=2.1, **kw):
    P.text(
        text,
        Shape(
            dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0),
            "JOINT+SHOPS",
            "photo",
            0.3,
            text,
        ),
        on=on,
        color=color,
        color_off=off,
        light=True,
        cap_mm=cap,
        weight=LETTER,
        **kw,
    )


for a in (
    ("Undo", 53.7, 61.27, 64.5, 66.62, "undo"),
    ("Save", 53.91, 60.74, 93.65, 95.79, "save"),
    ("Tap", 9.59, 14.55, 156.57, 159.26, "block.tap"),
    ("Tempo", 9.63, 18.8, 160.75, 163.44, "block.tap"),
    ("Quantize", 9.64, 22.12, 187.5, 189.88, "block.tap"),
    ("Fixed Length", 11.0, 29.17, 210.87, 213.68, "block.fixed"),
    ("Automate", 10.95, 24.05, 222.47, 224.6, "block.fixed", RED),
    ("New", 10.16, 16.21, 244.66, 246.79, "block.new"),
    ("Scale", 336.98, 344.55, 178.42, 180.56, "block.mode"),
    ("Layout", 357.15, 366.5, 178.16, 180.86, "block.mode"),
    ("Repeat", 336.18, 345.8, 200.97, 203.66, "block.repeat"),
    ("Accent", 356.22, 365.93, 201.08, 203.21, "block.repeat"),
    ("Double", 335.94, 345.51, 222.77, 224.9, "block.edit"),
    ("Loop", 335.91, 342.45, 227.06, 229.75, "block.edit"),
    ("Duplicate", 355.93, 369.19, 222.84, 225.61, "block.edit"),
    ("Convert", 335.84, 347.08, 239.03, 241.17, "block.edit"),
    ("Delete", 355.85, 364.95, 239.18, 241.31, "block.edit"),
    ("Octave", 347.55, 357.54, 257.15, 259.29, "block.octave"),
    ("Octave", 347.37, 357.39, 283.47, 285.61, "block.octave"),
    ("Page", 335.42, 342.06, 270.28, 273.0, "block.octave"),
    ("Page", 362.83, 369.52, 270.45, 273.17, "block.octave"),
    ("Shift", 338.96, 345.63, 297.8, 300.03, "block.shift"),
    ("Select", 358.02, 366.81, 297.68, 299.82, "block.shift"),
):
    word(*a)
word("M", 40.95, 44.03, 116.71, 119.15, "strip.track", cap=2.45)
word("S", 55.58, 57.84, 116.59, 119.17, "strip.track", cap=2.5)
# fractions and triangles sit a little different on every scene key, on both units the same way: centre of the triangle from the key centre, read on the retail unit
SCT = ((-1.84, 0.70), (-1.86, 0.52), (-2.19, 0.34), (-1.97, 0.39), (-1.99, 0.29), (-2.19, 0.35), (-2.25, 0.41), (-2.30, 0.31))
for i, (w_, wd) in enumerate(
    (("1/32t", 7.05), ("1/32", 6.1), ("1/16t", 7.2), ("1/16", 6.25), ("1/8t", 5.8), ("1/8", 4.5), ("1/4t", 5.75), ("1/4", 4.35))
):
    X, Y = 320.5 + SCT[i][0], yj[i] + SCT[i][1]
    word(w_, round(X - 0.95, 2), round(X - 0.95 + wd, 2), round(Y - 6.97, 2), round(Y - 4.6, 2), f"scene.{i + 1}", DIM, cap=2.15)
    T = [[round(X + 0.08 + a, 2), round(Y + b, 2)] for a, b in ((-1, -1.12), (1, 0), (-1, 1.12), (-1, -1.12))]
    P.print(
        "printed_line",
        [round(X - 1.25, 2), round(Y - 1.4, 2), round(X + 1.3, 2), round(Y + 1.4, 2)],
        "JOINT+SHOPS",
        points=T,
        line_mm=0.42,
        icon="small open triangle",
        on=f"scene.{i + 1}",
        color=DIM,
        color_off=OFFC,
        light=True,
    )
# the light bars sit a little different on every key, on both units the same way (mean of the retail unit and the maker's unit, +- 0.2)
BARS = dict(
    upper=(42.35, (2.58, 2.68, 2.67, 2.78, 2.80, 2.96, 2.97, 2.95), (-0.12, -0.09, -0.02, 0.04, 0.11, 0.16, 0.10, 0.19)),
    lower=(117.95, (-3.17, -3.02, -2.93, -2.82, -2.85, -2.83, -2.81, -2.74), (0.06, 0, 0, -0.02, 0.16, 0.15, 0.22, 0.25)),
)
for row, (y0, dy, dx) in BARS.items():
    for i in range(8):
        X, Y = cx[i] + dx[i], y0 + dy[i]
        P.print(
            "printed_fill",
            [round(X - 10.15, 2), round(Y - 0.575, 2), round(X + 10.15, 2), round(Y + 0.575, 2)],
            "JOINT+SHOPS",
            corner_r=0.55,
            icon="light bar",
            on=f"display_key.{row}.{i + 1}",
            color="#ffffff",
            color_off="#717475",
            light=True,
            note="takes any colour, fades toward both ends",
        )


def icon(name, on, X, Y, *prims, color=LIT, off=OFFC, **more):
    """prims: ('line', [[dx, dy]...], width) ('ring', dx, dy, outer radius, width[, from, to degrees clockwise from the rear]) ('fill', x0, y0, x1, y1[, r]) ('dot', dx, dy, dia); offsets in mm from X, Y"""
    kw = dict(icon=name, on=on, color=color, color_off=off, light=True, **more)
    for q in prims:
        if q[0] == "line":
            p = [[round(X + a, 2), round(Y + b, 2)] for a, b in q[1]]
            h = q[2] / 2
            shut = p[0] == p[-1]
            p = p + [p[1]] if shut else p
            P.print(
                "printed_line",
                [min(a for a, _ in p) - h, min(b for _, b in p) - h, max(a for a, _ in p) + h, max(b for _, b in p) + h],
                "JOINT",
                points=p,
                line_mm=q[2],
                **(dict(closed=True, corners="sharp") if shut else dict(ends="flat")),
                **kw,
            )
        elif q[0] == "ring":
            P.print(
                "printed_arc",
                [X + q[1] - q[3], Y + q[2] - q[3], X + q[1] + q[3], Y + q[2] + q[3]],
                "JOINT",
                centre=[X + q[1], Y + q[2]],
                r_outer=q[3],
                w_centre=q[4],
                w_ends=q[4],
                arcs=[dict(a0=q[5] if len(q) > 5 else 0, a1=q[6] if len(q) > 6 else 360)],
                **(dict(ends="round") if len(q) > 5 else {}),
                **kw,
            )
        elif q[0] == "fill":
            P.print("printed_fill", [X + q[1], Y + q[2], X + q[3], Y + q[4]], "JOINT", corner_r=q[5] if len(q) > 5 else 0.2, **kw)
        else:
            P.print(
                "printed_dots",
                [X + q[1] - q[3] / 2, Y + q[2] - q[3] / 2, X + q[1] + q[3] / 2, Y + q[2] + q[3] / 2],
                "JOINT",
                points=[[X + q[1], Y + q[2]]],
                dot_mm=q[3],
                **kw,
            )


sq = lambda x0, y0, x1, y1, w: (
    "line",
    [
        [x0 + w / 2, y0 + w / 2],
        [x1 - w / 2, y0 + w / 2],
        [x1 - w / 2, y1 - w / 2],
        [x0 + w / 2, y1 - w / 2],
        [x0 + w / 2, y0 + w / 2],
    ],
    w,
)
bar = lambda x, y0, y1, w: ("fill", x - w / 2, y0, x + w / 2, y1, 0.1)


def chev(d, a=0.855, h=1.88, e=1.03, w=0.61):
    return (
        "line",
        dict(
            up=[[-h, e], [0, -a], [h, e]],
            down=[[-h, -e], [0, a], [h, -e]],
            left=[[e, -h], [-a, 0], [e, h]],
            right=[[-e, -h], [a, 0], [-e, h]],
        )[d],
        w,
    )  # flat ends


def solid(p):  # a filled triangle for the kit: one thick closed line inside its corners
    (ax, ay), (bx, by), (cx_, cy_) = p
    a, b, c = math.hypot(bx - cx_, by - cy_), math.hypot(ax - cx_, ay - cy_), math.hypot(ax - bx, ay - by)
    ix, iy = (a * ax + b * bx + c * cx_) / (a + b + c), (a * ay + b * by + c * cy_) / (a + b + c)
    r = abs((bx - ax) * (cy_ - ay) - (cx_ - ax) * (by - ay)) / (a + b + c)
    q = [[round(ix + 0.5 * (x - ix), 3), round(iy + 0.5 * (y - iy), 3)] for x, y in p]
    return ("line", q + [q[0]], round(r, 2))


icon(
    "page with a cut corner",
    "strip.setup",
    14.53,
    42.28,
    ("line", [[-1.355, -1.825], [0.435, -1.825], [1.355, -0.905], [1.355, 1.825], [-1.355, 1.825], [-1.355, -1.825]], 0.36),
)
icon(
    "gear with eight teeth",
    "strip.setup",
    28.73,
    42.33,
    ("ring", 0, 0, 1.48, 0.34),
    *[
        ("line", [[1.3 * math.cos(a), 1.3 * math.sin(a)], [2.21 * math.cos(a), 2.21 * math.sin(a)]], 0.38)
        for a in [math.radians(22.5 + 45 * i) for i in range(8)]
    ],
)
icon(
    "light bulb",
    "strip.setup",
    42.62,
    42.42,
    ("ring", 0, -0.94, 1.43, 0.5, -122, 122),
    ("line", [[-0.99, -0.3], [0, 1.24]], 0.5),
    ("line", [[0.99, -0.3], [0, 1.24]], 0.5),
    ("fill", -0.545, 1.04, 0.545, 2.57, 0.1),
)
icon(
    "person: head ring open at the neck, body as a rounded frame",
    "strip.setup",
    56.76,
    42.33,
    ("ring", 0, -1.3, 1.04, 0.4, -145, 145),
    ("line", [[-1.275, 0.13], [1.275, 0.13], [1.275, 1.83], [-1.275, 1.83], [-1.275, 0.13]], 0.4),
)
icon(
    "padlock: solid body, arch with a small hole",
    "strip.track",
    14.41,
    118.14,
    ("fill", -1.355, -0.56, 1.355, 1.75, 0.35),
    ("ring", 0, -0.96, 1.095, 0.705),
)
icon("open square", "strip.track", 28.57, 117.99, sq(-1.455, -1.455, 1.455, 1.455, 0.69))
icon("metronome: ring and disc", "block.tap", 12.65, 177.46, ("ring", -1.57, 0, 1.31, 0.57), ("dot", 1.57, 0, 2.73))
icon(
    "four corner brackets",
    "block.new",
    13.03,
    257.79,
    *[("line", [[s * 0.69, u * 2.21], [s * 2.21, u * 2.21], [s * 2.21, u * 0.69]], 0.76) for s in (-1, 1) for u in (-1, 1)],
)
icon("ring", "block.new", 13.11, 272.07, ("ring", 0, 0, 2.73, 0.71))
icon(
    "open triangle",
    "play",
    13.49,
    294.12,
    ("line", [[-2.395, -2.735], [2.395, 0], [-2.395, 2.735], [-2.395, -2.735]], 0.66),
    color=GREEN,
    off="#696d6e",
)
icon("dial, open at the bottom", "strip.view", 320.88, 42.74, ("ring", 0, 0, 2.38, 0.57, -147, 147))
icon(
    "four bars",
    "strip.view",
    335.17,
    42.55,
    *[bar(x, y, 2.25, 0.38) for x, y in ((-2.115, -0.92), (-0.705, -2.2), (0.705, 0.45), (2.115, -2.2))],
)
icon("box with a dot", "strip.view", 349.16, 42.37, sq(-2.435, -1.81, 2.435, 1.81, 0.45), ("dot", -0.16, -0.04, 1.03))
icon("three bars", "strip.view", 363.37, 42.26, *[bar(x, -2.26, 2.26, 0.36) for x in (-2.09, 0, 2.09)])
icon("plus", "add", 320.4, 65.53, ("fill", -1.88, -0.255, 1.88, 0.255, 0.05), ("fill", -0.255, -1.88, 0.255, 1.88, 0.05))
HEADS = [[[s * x, s * y] for x, y in ((-2.746, -0.282), (-1.818, 1.02), (-0.646, -0.066))] for s in (1, -1)]
icon(
    "two arrows in a circle",
    "swap",
    320.33,
    94.57,
    ("ring", 0, 0, 1.96, 0.51, -84, 7),
    ("ring", 0, 0, 1.96, 0.51, 96, 187),
    solid(HEADS[0]),
    solid(HEADS[1]),
    head_corners=[[[round(320.33 + x, 2), round(94.57 + y, 2)] for x, y in h] for h in HEADS],
)
icon("dash", "main", 320.45, 114.92, ("fill", -3.18, -0.545, 3.18, 0.545, 0.1))
for d, X, Y in (("up", 352.74, 117.63), ("left", 338.54, 131.6), ("right", 367.25, 131.32), ("down", 353.08, 145.26)):
    icon("arrow " + d, "dpad", X, Y, chev(d))
icon("dot", "dpad", 352.89, 131.42, ("dot", 0, 0, 0.85))
for d, X, Y in (("up", 352.47, 263.62), ("down", 352.38, 279.08), ("left", 344.75, 271.36), ("right", 360.14, 271.4)):
    icon("arrow " + d, "block.octave", X, Y, chev(d, 0.915, 1.88, 1.05, 0.47))
icon(
    "grid of 3 x 4 dashes",
    "block.mode",
    339.7,
    159.52,
    *[("fill", x - 0.77, y - 0.325, x + 0.77, y + 0.325, 0.1) for x in (-2.09, 0, 2.09) for y in (-2.235, -0.745, 0.745, 2.235)],
)
icon("three bars", "block.mode", 359.88, 159.34, *[bar(x, -2.435, 2.435, 0.35) for x in (-2.26, 0, 2.26)])

# ---- rear wall ------------------------------------------------------------------------------------------------------------------------------------
Z = lambda z: RR(29 + z, "below the top edge, corner to corner of the wall")
RX = lambda x: RR(x, "corrected with the angled pictures, confirmed on the standalone photo")
SEC = "rear"
for id, x, name in (
    ("out2", 363.65, "Out 2"),
    ("out1", 347.95, "Out 1"),
    ("in2", 332.20, "In 2"),
    ("in1", 316.47, "In 1"),
    ("pedal2", 50.65, "Pedal 2"),
    ("pedal1", 34.92, "Pedal 1"),
    ("phones", 19.16, "Headphones"),
):
    P.put("jack_635", id, (RX(x), Z(-8.15)), SEC, name, face="rear")
P.put("optical_socket", "adat_out", (RX(275.95), Z(-7.95)), SEC, "ADAT Out", face="rear", lit=True)
P.put("optical_socket", "adat_in", (RX(247.10), Z(-7.95)), SEC, "ADAT In", face="rear")
P.put("jack_35", "midi_out", (RX(218.18), Z(-7.7)), SEC, "MIDI Out", face="rear")
P.put("jack_35", "midi_in", (RX(160.27), Z(-7.7)), SEC, "MIDI In", face="rear")
P.put("usb_a", "usb_a", (RX(131.28), Z(-9.8)), SEC, "USB-A", face="rear")
P.put("dc_in", "dc_in", (RX(103.01), Z(-9.4)), SEC, "DC 20 V 3 A", face="rear")
P.put("usb_c", "usb_c", (RX(69.70), Z(-9.85)), SEC, "USB-C", face="rear")
P.put("power_button", "power", (RX(7.48), Z(-10.85)), SEC, "Power", face="rear")


def fix(x):
    u = (x - 190) / 190
    return round(
        x - 1.148 - 1.281 * u + 1.231 * u * u + 0.83 * u**3, 2
    )  # the straight rear photo is not quite square: same correction as for the sockets


def rword(text, x0, x1, zt, zb, **kw):
    x0, x1 = fix(x0), fix(x1)
    P.text(
        text,
        Shape(
            dict(
                x0=x0,
                y0=round(29 + zb, 2),
                x1=x1,
                y1=round(29 + zt, 2),
                x=(x0 + x1) / 2,
                y=29 + (zt + zb) / 2,
                w=x1 - x0,
                h=zt - zb,
            ),
            "REAR+VF",
            "photo",
            0.3,
            text,
        ),
        face="rear",
        color="#c0c4c4",
        **kw,
    )


for a in (
    ("2", 363.58, 365.27, -14.93, -16.94),
    ("Out", 354.47, 359.32, -14.84, -16.88),
    ("1", 348.6, 349.74, -15.02, -17.02),
    ("2", 332.58, 334.27, -14.99, -17.0),
    ("In", 324.52, 327.0, -14.96, -16.96),
    ("1", 317.56, 318.7, -15.07, -17.07),
    ("Out", 275.41, 280.26, -15.16, -17.2),
    ("ADAT", 259.2, 266.76, -15.24, -17.24),
    ("In", 247.07, 249.55, -15.27, -17.27),
    ("MIDI Out", 213.62, 225.58, -15.38, -17.42),
    ("MIDI In", 156.35, 165.94, -15.56, -17.56),
    ("DC20V 3A", 96.24, 110.56, -13.6, -15.64),
    ("2", 49.47, 51.15, -15.5, -17.51),
    ("Pedal", 38.69, 46.3, -15.49, -17.53),
    ("1", 34.11, 35.25, -15.6, -17.6),
):
    rword(*a, cap_mm=2.0, weight="Medium")


def rmark(name, x0, x1, zt, zb, *lines, arcs=(), dots=()):
    """small icon on the rear wall: lines and arcs in mm from the middle of its box, as the viewer behind the unit sees it (x to the viewer's right, z up)"""
    x0, x1 = fix(x0), fix(x1)
    mx, mz = (x0 + x1) / 2, 29 + (zt + zb) / 2
    kw = dict(face="rear", icon=name, color="#c0c4c4")
    R_ = lambda r: [mx - r, mz - r, mx + r, mz + r]
    P.print("printed_icon", [x0, 29 + zb, x1, 29 + zt], "REAR", **kw)
    for p, w in lines:
        P.print(
            "printed_line",
            [x0, 29 + zb, x1, 29 + zt],
            "REAR",
            points=[[round(mx - a, 2), round(mz + b, 2)] for a, b in p],
            line_mm=w,
            **kw,
        )
    for dx, dz, r, w, a0, a1 in arcs:
        P.print(
            "printed_arc",
            [mx - dx - r, mz + dz - r, mx - dx + r, mz + dz + r],
            "REAR",
            centre=[round(mx - dx, 2), round(mz + dz, 2)],
            r_outer=r,
            w_centre=w,
            w_ends=w,
            arcs=[dict(a0=a0, a1=a1)],
            **kw,
        )
    for dx, dz, d in dots:
        P.print(
            "printed_dots",
            [mx - dx - d / 2, mz + dz - d / 2, mx - dx + d / 2, mz + dz + d / 2],
            "REAR",
            points=[[round(mx - dx, 2), round(mz + dz, 2)]],
            dot_mm=d,
            **kw,
        )


rmark(
    "USB sign",
    129.5,
    134.2,
    -15,
    -18,
    ([[-1.64, -0.1], [1.92, -0.1]], 0.3),
    ([[-0.7, -0.1], [0.2, 1.0], [0.77, 1.04]], 0.3),
    ([[-0.4, -0.1], [0.4, -1.15], [1.0, -1.2]], 0.3),
    dots=[(-1.64, -0.1, 1.0), (1.92, -0.1, 0.85), (0.77, 1.04, 1.0), (1.02, -1.2, 0.95)],
)
rmark(
    "plug polarity: minus ring outside, plus pin inside",
    98.8,
    108.0,
    -17.3,
    -19.5,
    ([[-2.1, 0], [-0.8, 0]], 0.3),
    ([[0.32, 0], [2.1, 0]], 0.3),
    ([[-3.7, 0], [-2.9, 0]], 0.25),
    ([[2.9, 0], [3.7, 0]], 0.25),
    ([[3.3, 0.4], [3.3, -0.4]], 0.25),
    arcs=[(-3.3, 0, 1.2, 0.35, 0, 360), (3.3, 0, 1.2, 0.35, 0, 360), (0.32, 0, 1.1, 0.35, -50, 230)],
    dots=[(0.32, 0, 0.8)],
)
rmark(
    "this unit, lead, laptop",
    65.0,
    74.4,
    -14.3,
    -18.0,
    ([[-4.45, 1.3], [-1.45, 1.3], [-1.45, -1.6], [-4.45, -1.6], [-4.45, 1.3]], 0.45),
    ([[-4.2, 0.9], [-1.7, 0.9]], 0.5),
    ([[-1.2, -0.4], [1.2, -0.4]], 0.35),
    ([[1.4, -0.4], [1.4, 1.6], [4.35, 1.6], [4.35, -0.4]], 0.45),
    ([[1.4, -0.4], [4.4, -0.4], [4.5, -1.6], [1.3, -1.6], [1.4, -0.4]], 0.4),
)
rmark(
    "headphones",
    16.6,
    20.8,
    -14.6,
    -18.0,
    ([[-0.97, -0.8], [-0.97, -1.55]], 0.85),
    ([[0.97, -0.8], [0.97, -1.55]], 0.85),
    arcs=[(0, -0.2, 2.1, 0.45, -105, 105)],
)
P.brand([180.1, 14.0, 198.0, 22.5], "REAR+VF", "maker mark between MIDI Out and MIDI In", face="rear")

# ---- bottom prints (the kit has no bottom list, so they go into an own block) --------------------------------------------------------------------------
P.extra["bottom_panel"] = dict(
    note="x from the player's left, y from the rear, as on the top: seen from below the words run from high x to low x",
    prints=[
        dict(
            kind="printed_text",
            text="Input 20V, 3A \u2022 This device may contain a battery 12.8V / 3800mAh / 48.64Wh",
            rect=[309.8, 307.85, 367.3, 309.4],
            size_mm=1.55,
            cap_mm=1.2,
            weight="Medium",
            color="#c8cdd0",
            src="BOTTOM",
            note="read at 1.8 px per mm: the numbers fit together (12.8 V x 3.8 Ah = 48.64 Wh), single commas and dots may be wrong",
        ),
        dict(
            kind="printed_text",
            text="Designed and engineered by [maker] in Berlin \u2022 [product name] \u2022 Model HWPU03/00 \u2022 Pat. [maker site]/patents",
            rect=[288.4, 310.65, 367.3, 312.2],
            size_mm=1.55,
            cap_mm=1.2,
            weight="Medium",
            color="#c8cdd0",
            src="BOTTOM",
            note="read at 1.8 px per mm; the word before the web address may be another short word; leave the maker name out",
        ),
        dict(kind="brand_mark", rect=[12.5, 305.4, 82, 313], what="row of approval marks", note="leave blank", src="BOTTOM"),
        dict(
            kind="brand_mark",
            rect=[168, 154.3, 213.7, 163.9],
            what="sunk maker mark and product name in the middle of the plate",
            note="leave blank: never draw a maker logo",
            src="BOTTOM",
        ),
    ],
)

# ---- the standalone version ---------------------------------------------------------------------------------------------------------------------------------
P.extra["variants"] = [
    dict(
        id="standalone",
        name="Push 3 with built-in computer",
        same_as_controller="Case, top face, pads, keys, knobs, display, touch strip, every socket and the power button: compared picture by picture. Lit marks on the top agree within 0.10 to 0.13 mm (median), sockets within 0.38 mm (worst), same order and words.",
        src="S_TOP1+S_TOP2+S_REAR",
        differs=[
            dict(
                what="heat sink",
                controller="none: five plugs in the back plate",
                standalone="black metal heat sink with fins, held by five screws",
                piece="heat_sink",
                src="KIT2+UPG+VF",
            ),
            dict(what="weight", controller="3.1 kg", standalone="3.95 kg", src="SPEC"),
            dict(
                what="power",
                controller="USB-C or the 20 V 3 A supply",
                standalone="battery inside, 2 to 2.5 hours, or the supply",
                src="SPEC+MANUAL",
            ),
            dict(
                what="inside",
                controller="battery spacer, no processor",
                standalone="Intel Core i3 of the 11th generation, 8 GB memory, 256 GB SSD (M.2, 81 x 22 mm measured), battery on a plate 242 x 170.7 mm, WiFi with two antennas",
                src="SPEC+KIT2+UPG",
            ),
        ],
        seen_once="On one maker picture of a standalone unit (S_ANGLE) a small ring, about 2.5 mm wide, shows on the right wall at about y 43, 23 mm above the desk. The right wall of the controller is plain there (FR). Its meaning was not found, so it is not modelled. On another maker picture of a standalone unit (S_PADS) the volume knob stands about 1.5 mm higher than on the shop units; the shop photo of the standalone unit from behind shows the usual height.",
        not_seen="No picture shows the whole bottom of a standalone unit; the fins were seen from behind (VF) and in the kit pictures.",
    )
]
lnum = lambda v, src, tol, how: dict(v=v, c="photo", src=src, tol=tol, how=how)
P.extra["lettering"] = dict(
    nearest_free="Inter: SemiBold for the lit words on the keys, Medium for the rear wall and the bottom",
    link="https://github.com/rsms/inter",
    capital_mm=lnum(
        2.1, "SHOPS", 0.1, "letters drawn, blurred like the picture and fitted to raw pixels, 50 fits of 23 words, spread 0.04"
    ),
    capital_mm_M_and_S=lnum(
        2.47, "SHOPS+JOINT", 0.1, "the single letters for Mute and Solo are larger; same fit on five pictures"
    ),
    capital_mm_rear=lnum(2.0, "VF+REAR", 0.1, "9.8 px at 4.92 px per mm in the video still; also fits the straight rear photo"),
    capital_mm_bottom=lnum(1.2, "BOTTOM", 0.15, "same fit, 1.8 px per mm"),
    spacing="normal: on the sharp pictures the 21 different words are as wide as in Inter SemiBold (mean +0.2 %, spread 2 %, worst 4 %)",
    compared="22 free typefaces on MIDI Out, ADAT and Out in the sharp video still and eight of them on the key words; Inter leaves the smallest rest (0.19; Jost 0.32, Poppins 0.29)",
    differs="None of the 22 fits exactly, so the real typeface is another one; its name was not found. Seen: the digit 1 on the scene keys has a foot line and the digits stand on equal widths; t has a curved foot.",
    note="line widths of the icons are good to +- 0.1 mm: on the brightest of the four pictures they look 0.1 mm wider",
)
P.extra["light_states"] = dict(
    ready="white words and icons",
    idle="scene keys, Loop, left Page: dim (#494b4d to #4e5253)",
    playing="Play green (#3cc8a0), Automate red (#dc4460) while on, scene keys green",
    off="words nearly invisible (#44484b), light bars and dash grey (#717475)",
    colours="pads and light bars: any RGB colour; standard white is #cccccc in the notes (LEDDOC)",
)
P.extra["regular_layout"] = dict(
    columns_x=[round(v, 2) for v in cx],
    pad_rows_y=[round(v, 2) for v in yj],
    note="the eight encoders, both rows of display keys and the pads share the same columns; the scene keys share the pad rows",
    rest_sd_mm=0.06,
)
P.extra["top_panel"] = dict(
    note='prints with "on" lie on the top of that key, not on the case; color is lit, color_off is the look with the light off. All prints are tag photo: place +- 0.3 mm on this unit (+- 0.6 mm on any unit), letter height and line width +- 0.1 mm; rect is the box round the ink, cap_mm the height of a capital letter'
)

# ---- checks, cameras, gaps --------------------------------------------------------------------------------------------------------------------------------------
P.check("case depth (width 380 is the scale)", 316.55, 318, "SPEC", 1.0)
P.check("shape: width to depth, on four other pictures (published 380 : 318 = 1.195)", 1.2002, 1.2004, "SHOPS", 0.2)
P.check("top edge to foot", 28.46, 29, "SPEC", 2.0)
P.check("desk to the top of the encoders (side edge 15.25 + rim 0.3 above the top face)", 29 + 15.55, 44.5, "SPEC", 1.0)
P.check("width of the picture on the display", 231.5, 230.4, "SWEELEE", 1.0)
P.check("depth of the picture on the display", 38.6, 38.4, "SWEELEE", 1.0)
P.check("SSD in the kit picture against the M.2 2280 length", 81, 80, "KIT2", 1.5)
P.check("USB-A opening against the standard", 12.1, 12.5, "REAR", 4)
for k, f, n in (
    ("TOP", "top", "Photo, straight from above"),
    ("FRONTHI", "front-high", "Photo, high from the front"),
    ("REARHI", "rear-high", "Photo, high from behind"),
    ("FR", "front-right", "Photo, front and right"),
    ("FL", "front-left", "Photo, front and left"),
    ("RL", "rear-left", "Photo, rear and left"),
    ("CLOSEL", "close-left", "Photo, close-up left"),
    ("CLOSER", "close-right", "Photo, close-up right"),
    ("S_ANGLE", "angle", "Maker picture, standalone version, rear right half"),
    ("S_PADS", "pads", "Maker picture, standalone version, from the front left"),
):
    P.camera_file(k, f"work/cam-{f}.json", n)
P.flat_file(
    "SHOP4",
    "work/flat-row4.json",
    "The picture was first laid flat with its own camera on the level of the key tops. All 42 keys and key blocks and the display lie within 0.5 mm. The knobs stand 11 to 15 mm above that level and look shifted; at the pads and the touch strip the search jumps to the other side of the groove; all were checked by eye and by their gap lines and lie right.",
)
P.gaps += [
    "Depth: the published 318 mm is 1.45 mm more than every picture shows when 380 mm is the width (316.55 +- 0.3; twelve pictures give the same shape within 0.1 mm). Nothing on the unit explains it. Use 316.55; if a real unit measures 318, stretch y by 0.46 %.",
    "Scale: the screen measures 0.47 % larger than the size a shop gives (230.4 x 38.4 mm). All x and y may therefore be up to 0.5 % too large (1 mm over half the width). A calliper on one pad pitch (29.03 mm) would settle it.",
    "No to-scale drawing is open from here: the manual (figures on pages 5 and 6) and the maker's own pictures lie on closed hosts. All places come from photos of 800 to 1,600 px; wanted.md in the private folder lists what would help.",
    "Two units: on the four sharp maker pictures (an earlier unit) Tap, Tempo, the metronome sign and Quantize sit 0.5 to 0.6 mm further right, the padlock 0.35 mm further right and 0.4 mm further back, the signs under New and the play triangle 0.25 to 0.35 mm further back, the fractions and triangles of the scene keys 0.4 mm further left and 0.3 mm further back, and the lit dot of the touch strip on its rib. The packet follows the retail unit of the shop photos: printing places are good to +- 0.3 mm for that unit, +- 0.6 mm for any unit.",
    "Rise of the keys and the ribs: 0.35 to 0.5 mm +- 0.2 for keys; the ribs are about 0.3 mm high by their shadow, too small to measure.",
    "Screw threads: the only source (a forum) contradicts itself.",
    "Case plastic, window material, metal of the back plate, wall thickness: not found.",
    "Left and right: the end walls were seen at an angle only; they are plain.",
    "The look of the power button when it is off was not seen.",
    "Inside pictures: links only (iFixit, a maker guide, one owner), the hosts are closed from here.",
    "The function of Lock, Stop Clip, Help, User and Double Loop is taken from their names and the tested MIDI list; the manual text does not explain them by name.",
]
P.brief = dict(
    summary="A flat black pad controller: one plain moulded case without seams, 64 white glowing pads, a wide thin display window, eight slim encoders, two more knobs, one jog wheel and flush rubber keys that carry only lit words and icons. The look depends on three things: the black on black (keys, ribs and case have the same colour, only 0.35 mm gaps and thin rim lights show them), the soft glow of the white pads, and small sharp white icons.",
    start_from="No measured unit has this shape. Take the plain rounded case and the pad grid of a pad controller, then cut the openings from assembly.json.",
    new_shapes=[
        "Key slabs with raised ribs: every group of keys is one slab; `ribs` and `zones` in the dossier give the lines and the switches.",
        "Direction pad: slab with a raised square ring and a dot.",
        "Block with four diagonal ribs (Octave and Page).",
        "Pad sheet: 64 pads that grow out of one white sheet, light grey grooves.",
        "Long touch strip with a rib and 31 light dots.",
        "Display window that stands 0.45 mm proud with the picture 5 mm below it.",
        "Back plate with plugs (controller) or a finned heat sink (standalone).",
        "Words and icons: the nearest free typeface is Inter (SemiBold on the keys, Medium on the rear wall); capitals are 2.1 mm high on the keys, 2.0 mm on the rear wall. The icons are plain lines 0.35 to 0.75 mm wide: draw them from the points and widths in the dossier (`top_panel`, `lettering`). Print them small: glow makes them look bigger in photos.",
    ],
)
P.play += [
    "Pads: play notes, drums, steps or start clips; they feel force, pressure and the finger place.",
    "Display encoders: change the value the display shows above or below them; they feel the finger.",
    "Volume: main, headphone or cue level; press to change what it controls (MAG: it presses in).",
    "Tempo knob: tempo; press for swing.",
    "Jog wheel: turn to browse, press to choose, push left or right to step back or in.",
    "Touch strip: pitch bend or modulation; one dot shows the value.",
]
for it in P.items:
    if it["face"] == "top":
        for z in it["kw"].get("zones", []):
            P.play.append(f"{z['name']}: {z['does']} (CC {z['cc']}).")
        if it["kw"].get("does") and not it["id"].startswith("display_key") and not it["id"].startswith("scene"):
            P.play.append(f"{it['name']}: {it['kw']['does']} (CC {it['kw']['cc']}).")
P.play += [
    "Scene keys: start the clips in the row beside them; with Repeat on they set the rate 1/4 to 1/32t.",
    "Display keys: choose or switch what the display shows next to them.",
    "MIDI numbers come from open notes that were tested on the unit (MAPDOC); pads send notes 36 (front left) to 99 (rear right).",
]

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.exit(0 if P.write(OUT) else 1)
