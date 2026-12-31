"""Reloop Neon packet. Run from the packet folder:
     MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/reloop-neon/.

How the numbers were made
- QSG page 3 is the maker's vector drawing of the top and of the left end (mm by its outline 223 x 123): places, heights of the case, feet, sockets.
- The shop's straight studio photo (3000 px) and the straight photo of a review (4272 px) were laid flat; every printed word, sign and dot was read
  from them (two different units, they agree within 0.05 mm).
- Nine more photos were solved as cameras (0.03 to 0.09 mm); heights, caps and side walls were read from those.
- Pads, keys and lights as photographed fit their places in the drawing within 0.1 mm once the photo frame is scaled by 0.997 (M below). The outline of
  the case then comes out at 223.1 x 122.75. All printing goes through M, so it sits where it really is against pads and keys.
- Frame of the packet = the maker's drawing: 0,0 is the rear left corner of the outline seen from above."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape, load

ID = "reloop-neon"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
# photo frame -> drawing, about the middle of the unit (56 pads, keys and lights, rest 0.02 to 0.10 mm)
SX, SY = 0.99727, 0.99878
mx = lambda x, y: 111.5 + SX * (x - 111.5) + 0.00104 * (y - 61.5) + 0.251
my = lambda x, y: 61.5 + 0.00137 * (x - 111.5) + SY * (y - 61.5) - 0.160

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
S = P.source
S(
    "QSG",
    "manual/Reloop-Reloop_neon_quick_start_guide.pdf",
    page=3,
    title="Maker's quick start guide p.3: vector drawing of the top and of the left end",
    tag="drw",
    tol=0.15,
)
S(
    "IM",
    "manual/Reloop-232520_Reloop_IM.pdf",
    page=4,
    title="Maker's guide 2.0 of the edition sold now, p.4: names and functions of all controls",
    tag="pub",
)
S(
    "IM2",
    "manual/Reloop-232520_Reloop_IM.pdf",
    page=2,
    title="Maker's guide 2.0, p.2: sampler section, play modes and their lights",
    tag="pub",
)
S(
    "MIDI",
    "manual/Reloop-NEON_MIDI-Map.pdf",
    page=1,
    title="Maker's MIDI map: five lights for each pad, velocity and aftertouch of the pads",
    tag="pub",
)
S(
    "SPEC",
    url="https://www.reloop.com/reloop-neon",
    title="Maker's product page: size, weight, sockets, what is in the box",
    kind="page",
    tag="pub",
)
S(
    "BON",
    url="https://www.bonedo.de/artikel/reloop-neon-test/",
    title="Review with the unit in hand: underside, feel of the keys, weight, box",
    kind="page",
    tag="3p",
)
S(
    "TH",
    "photo/thomann_10330689.jpg",
    title="Shop studio photo, straight from above, 3000 px, first edition, lit",
    tag="photo",
    tol=0.15,
)
S("T669", "photo/thomann_10330669.jpg", title="Shop studio photo, high view from the front, 3000 px", tag="photo")
S(
    "T674",
    "photo/thomann_10330674.jpg",
    title="Shop studio photo, three-quarter view from the front right, 3000 px",
    tag="photo",
    tol=0.2,
)
S(
    "T679",
    "photo/thomann_10330679.jpg",
    title="Shop studio photo, three-quarter view from the front left, 3000 px",
    tag="photo",
    tol=0.2,
)
S("T684", "photo/thomann_10330684.jpg", title="Shop studio photo, high view from the rear, 3000 px", tag="photo", tol=0.3)
S(
    "T694",
    "photo/thomann_10330694.jpg",
    title="Shop close-up of the front right corner and the plain right wall, 3000 px",
    tag="photo",
    tol=0.15,
)
S(
    "T699",
    "photo/thomann_10330699.jpg",
    title="Shop close-up of the left wall with USB and LINK sockets and of the left encoder, 3000 px",
    tag="photo",
    tol=0.15,
)
S(
    "T704",
    "photo/thomann_10330704.jpg",
    title="Shop close-up of the rear wall with the NEON word and of the right encoder, 3000 px",
    tag="photo",
    tol=0.15,
)
for k, n, t in (
    ("R01", "01", "whole unit switched off, steep view from the front"),
    ("R02", "02", "low view from the front, switched off: both logo zones of the front wall"),
    ("R03", "03", "low straight view of the left end, switched off: both sockets in their niche"),
    ("R04", "04", "low view from the rear, switched off: maker logo zone, NEON word, lock slot and lock sign"),
    ("R05", "05", "straight from above at 4272 px, switched off: all printing, unlit pads and keys"),
    ("R06", "06", "close-up from above of the left side, switched off"),
    ("R07", "07", "close-up from above of the right side, switched off"),
    ("R08", "08", "sampler mode: loaded pads yellow, SAMPLER key lit, cable plugged in"),
    ("R09", "09", "slicer mode: pads blue and green, SLICER key purple"),
    ("R10", "10", "hot cue mode: eight pad colours, HOT CUE red"),
    ("R11", "11", "close-up with a finger on the MODE key: light in pads and keys"),
    ("R12", "12", "close-up of a hand on the right encoder"),
):
    S(k, next(r["file"] for r in P.saved if f"/bonedo_{n}_" in r["file"]), title=f"Review photo {n}: {t}", tag="photo", tol=0.2)
S("TP", "photo/reloop_232520_Reloop_TP.jpg", title="Maker picture, straight from above, edition sold now", tag="photo")
S(
    "PP",
    "photo/reloop_232520_Reloop_PP.jpg",
    title="Maker picture, three-quarter view from the front right, edition sold now",
    tag="photo",
)
S("BA", "photo/reloop_232520_Reloop_BA.jpg", title="Maker picture from the rear, edition sold now", tag="photo")
S(
    "AB1",
    "photo/reloop_232520_Reloop_AB1.jpg",
    title="Maker picture, three-quarter view from the front left, edition sold now",
    tag="photo",
    tol=0.4,
)
S(
    "AB2",
    "photo/reloop_232520_Reloop_AB2.jpg",
    title="Maker picture, two units joined by the link cable, plugs in the left walls",
    tag="photo",
    tol=1.0,
)
S(
    "CABLES",
    "photo/reloop_highlight.jpg",
    title="Maker page picture: two units joined by the link cable, plugs in the left end",
    tag="photo",
    tol=1.0,
)
S("KEYS", "photo/reloop_detail_performance_mode.jpg", title="Maker close-up of the mode keys and their printing", tag="photo")
S("RGB", "photo/reloop_detail_smart_colour.jpg", title="Maker close-up of pads, small lights and both encoders", tag="photo")
S(
    "GCR",
    "photo/guitarcenter_J26880000000000-01-2000x2000.jpg",
    title="Maker picture of the first edition from the rear, 2000 px",
    tag="photo",
)
S(
    "GCL",
    "photo/guitarcenter_J26880000000000-04-2000x2000.jpg",
    title="Maker picture of two first-edition units, left walls and link cable, 2000 px",
    tag="photo",
)
S(
    "TRK",
    "photo/reloop_traktor-guide-p1-top.png",
    title="Maker's straight top picture in the Traktor guide, 2953 px, first edition, lit",
    tag="photo",
    tol=0.2,
)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W, D = pub(223, "SPEC"), pub(123, "SPEC")
H = drw(19.11, "QSG", "left end view: desk to top face", 0.15)
FOOT = drw(3.27, "QSG", "left end view: height of the feet", 0.1)
SEAM = drw(17.13, "QSG", "left end view: joint between lower shell and top cover, above the desk", 0.1)
R0 = drw(9.81, "QSG", "corner of the outline seen from above; the photos show the same", 0.15)
P.identity = dict(
    brand="Reloop",
    model="Neon",
    maker="Global Distribution GmbH & Co. KG",
    category="pad controller",
    decks=4,
    mixer_channels=0,
    article_no=pub(232520, "SPEC"),
    year_released=tp(2014, "BON", "review of January 2015 calls it new"),
    status="current: the edition sold now differs from the first one only in the maker logo",
    colours=["black"],
    editions=[
        "Edition measured for printing and heights: the first one (boxed maker logo), on two real units. Edition sold now: every printed word, key and light at the same place on the maker's pictures; the maker logo is drawn without the box, so only the logo zones differ.",
        "The maker's own pictures are retouched: on them the NEON word on the rear wall is smaller (x 51.3 to 69.3) and the lock sign stands upright. Both real units have the large word and the lying sign, as in this packet.",
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=R0,
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(16.1, "SPEC", "the case without its feet"), weight_kg=pub(0.359, "SPEC")
    ),
    measured=dict(
        case_height_without_feet_mm=H - FOOT,
        height_to_encoder_top_mm=H + photo(13.27, "T704", "encoder", 0.15),
        width_seen_on_photos_mm=photo(
            223.1,
            "T674+T679+T684+R05",
            "outline of two real units on four photos, scale from the drawn places of pads, keys and lights",
            0.3,
        ),
        depth_seen_on_photos_mm=photo(122.75, "T674+T679+T684+R05", "the same", 0.2),
        joint_above_desk_mm=SEAM,
    ),
    feet=dict(count=4, width_mm=12.62, centres_mm=None, note="y of the feet is drawn, x is not known: see gaps"),
    engine=dict(
        body_color="#1b1b1f",
        face_color="#1b1b1f",
        top_color="#1b1c20",
        legend_color="#eef3f7",
        legend_dim_color="#8a8e96",
        top_roughness=0.6,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="top cover",
        material="plastic",
        finish="matt black with a very fine grain; all lettering printed on it",
        color="#1b1c20",
        src="TH",
    ),
    dict(
        part="lower shell",
        material="plastic",
        finish="same matt black, same fine grain, a hair more satin on the walls",
        color="#1b1b1f",
        src="T694",
    ),
    dict(
        part="pads",
        material="translucent milky plastic or silicone (the review feels no click)",
        finish="satin, light passes through the whole pad",
        color="#ccd5dc",
        src="R05",
    ),
    dict(
        part="keys",
        material="translucent milky plastic with a black printed window",
        finish="satin; window a little glossier",
        color="#8795a5",
        src="R05+TH",
    ),
    dict(part="small lights", material="smoked translucent plastic", finish="satin", color="#454e5c", src="R05+TH"),
    dict(part="encoder knobs", material="plastic", finish="black satin with a fine grain", color="#1a1a1e", src="T704"),
    dict(
        part="encoder rims",
        material="solid coloured plastic, not lit",
        finish="satin",
        color="orange #d8601a left, blue #0a9dc4 right",
        src="T699+T704+R04",
    ),
]
P.specs = dict(
    power="USB bus",
    weight_kg=0.359,
    interface="USB MIDI, no driver, no audio",
    pads="8, sensitive to velocity and aftertouch, RGB lit",
    lights="5 small lights for each pad (40), 12 lit keys",
    link="two units can be joined with a 3.5 mm cable and share one USB cable",
    software="Serato DJ; maps for VirtualDJ and Traktor",
    in_the_box="USB cable (two A plugs to one mini-B), 3.5 mm link cable, guide",
    stand="fits the maker's Modular Stand (not measured)",
)
P.io = [
    dict(panel="left", what="USB, mini-B socket", count=1),
    dict(panel="left", what="LINK, 3.5 mm jack to a second Neon", count=1),
    dict(panel="rear", what="lock slot (Kensington)", count=1),
    dict(panel="right", what="nothing: plain wall", count=0),
    dict(panel="front", what="nothing but the two printed logos", count=0),
]
P.check(
    "width of the case on four photos of two units, scale from the drawn places of pads, keys and lights",
    photo(223.1, "T674+T679+T684+R05"),
    223,
    "SPEC",
    0.5,
)
P.check("depth of the case, same photos", photo(122.75, "T674+T679+T684+R05"), 123, "SPEC", 0.5)
P.check("height of the case without its feet, drawing", 19.11 - 3.27, 16.1, "SPEC", 2.0)
P.check("pad 30 mm by the review, cap on the straight photo", photo(30.37, "TH"), 30, "BON", 2.0)
P.check("lock slot, width against the Kensington standard", photo(6.95, "R04"), 7.0, "R04", 2.0)

# ---- 3. pieces -------------------------------------------------------------------------------------------------------------------
BLACK, MILK, PADOFF, LAMPOFF, FIELD = "#1b1b1f", "#8795a5", "#ccd5dc", "#454e5c", "#0c0b10"
WHITE, GREY, GREYW, DOT, DARK = "#eef3f7", "#8a8e96", "#9aa4ac", "#a2adb5", "#0b0a0f"


def bez(t):
    a, b, c, d = (3.84, 4.70), (4.08, 3.86), (4.87, 3.27), (5.76, 3.27)
    return [(1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t**3 * d[i] for i in (0, 1)]


SHELL = [[round(i, 3), round(z - 3.27, 3)] for i, z in (bez(t) for t in (1, 0.8, 0.6, 0.4, 0.2, 0))] + [[0.23, 13.86]]
LEAN = (3.84 - 0.23) / (17.13 - 4.70)  # how far the walls move in for each mm down
wall = lambda z: round(0.23 + (17.13 - z) * LEAN, 2)  # inset of the wall at a height above the desk
NX, NY0, NY1, NZ0 = 3.2, 13.45, 41.55, 6.9  # niche of the sockets
USB_Y, USB_Z, LNK_Y, LNK_Z = 21.44, 12.08, 33.90, 12.67
LOCK_X, LOCK_Z = 33.10, 12.75
mid = lambda x, y: (round(x - 111.5, 2), round(y - 61.5, 2))
nx, ny = mid(0, (NY0 + NY1) / 2)
ux, uy = mid(NX, USB_Y)
lx, ly = mid(NX, LNK_Y)
kx, ky = mid(LOCK_X, 0)
P.part(
    "bottom_case",
    "Lower shell: bottom and four leaning walls",
    "chassis",
    dict(w=W, d=D, h=SEAM - FOOT),
    dims=dict(
        corner_r=R0,
        wall_top_inset=drw(0.23, "QSG", "the wall starts this far inside the edge of the cover", 0.08),
        wall_foot_inset=drw(3.84, "QSG", "where the straight wall ends, 4.70 above the desk", 0.12),
        wall_lean_deg=drw(16.2, "QSG", "from upright; photos 15.6 to 15.8", 0.5),
        bottom_inset=drw(5.76, "QSG", "where the flat underside begins, all round", 0.2),
        niche_depth=photo(3.2, "R03+T699", "upright face of the niche, in from the outer edge of the cover", 0.2),
        niche_y0=photo(13.45, "R03+QSG", "rear side of the niche: 13.2 at the top, 13.9 at its foot", 0.3),
        niche_y1=photo(
            41.55, "R03+QSG", "front side of the niche: 41.7 at the top, 41.3 at its foot; the drawing says 42.2", 0.4
        ),
        niche_foot_z=drw(6.9, "QSG", "above the desk: where the upright face meets the leaning wall", 0.3),
        usb_hole_w=drw(7.8, "QSG", "opening for the USB shell, 0.05 mm of play each side", 0.2),
        link_hole_dia=photo(7.3, "R03+T699", "round hole of the LINK jack", 0.15),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="drw",
        src="QSG",
        tol=0.15,
        base="flat underside, 3.27 mm above the desk; x and y from the middle of the case",
        solids=[
            dict(inset=SHELL, w=223, d=123, r=9.81),
            dict(box=[4.2, NY1 - NY0, 12.5], at=[nx + 1.1, ny, 2.5], cut=True),
            dict(xy=[[-4, -3.9], [6, -3.9], [6, 3.9], [-4, 3.9]], h=4.0, at=[ux + 1.0, uy, USB_Z - 3.27 - 2.0], cut=True),
            dict(cyl=[7.3, 9], at=[lx - 1.0, ly, LNK_Z - 3.27], axis=[1, 0, 0], cut=True),
            dict(box=[6.95, 6.0, 3.3], at=[kx, ky + 2.6, LOCK_Z - 3.27 - 1.65], cut=True),
        ],
    ),
    material="plastic",
    colour=BLACK,
    finish="matt black, very fine grain on the walls",
    detail=[
        "The outline is the same rounded rectangle at every height: all four walls lean in by the same amount from top to bottom (16 degrees), so the unit seems to float.",
        "Below 4.70 mm above the desk the wall turns into the flat underside in one soft curve.",
        "The joint to the top cover is a fine dark line round the whole unit, 17.13 mm above the desk; the cover stands 0.23 mm out over the wall.",
        "Left wall: an upright niche for the two sockets. It is open at the top up to the cover, its side faces lean a little (wider at the top) and its foot runs out into the leaning wall.",
        "Right wall: plain. Front and rear wall: only printing, and the lock slot in the rear wall.",
        "Bottom: six countersunk screws, two stickers and four stuck-on rubber feet (words of the review; no picture of the underside exists).",
    ],
    refs=[
        ("QSG", "left end: profile, niche, sockets, feet"),
        ("R03", "left wall, straight"),
        ("T694", "right wall and corner"),
        ("R04", "rear wall"),
        ("R02", "front wall"),
        ("T699", "niche from above"),
    ],
    build=[
        "Stack the rounded rectangle 223 x 123, corner radius 9.81, with the insets of the profile from the underside up.",
        "Cut the niche (upright face 3.2 mm inside the outer edge), then the USB opening and the LINK hole into that face, and the lock slot into the rear wall.",
        "Give the leaning walls the same fine grain as the top.",
    ],
    unknown=[
        "wall thickness and everything inside",
        "whether bottom and walls are one piece",
        "places and size of the six screws, the two stickers and their text",
        "how deep the lock slot goes",
    ],
)
COVER = [[0.25, 0], [0.04, 0.72], [0, 0.99], [0.13, 1.47], [0.45, 1.82], [1.0, 1.98]]
P.part(
    "top_cover",
    "Top cover",
    "plate",
    dict(w=W, d=D, h=H - SEAM),
    dims=dict(
        corner_r=R0,
        edge_round=drw(1.0, "QSG", "the top edge is rounded over the outer 1.0 mm; widest 0.99 mm above the joint", 0.15),
    ),
    look=dict(type="plate"),
    profile=dict(kind="inset", inset=COVER, base="joint with the lower shell", c="drw", src="QSG", tol=0.1),
    material="plastic",
    colour="#1b1c20",
    finish="matt black, very fine grain; white and grey screen print",
    detail=[
        "Flat face with a softly rounded edge all round, corners 9.81 mm.",
        "Openings follow the caps closely: 0.1 to 0.15 mm gap round a pad, 0.25 to 0.4 mm round a key, 0.1 to 0.2 mm round a small light.",
        "Printed lettering lies in the surface; three dotted fields are printed too, they are not holes.",
    ],
    refs=[
        ("QSG", "outline, openings and edge profile"),
        ("TH", "finish and all printing"),
        ("R05", "the same, switched off"),
        ("T694", "rounded edge and joint"),
    ],
    build=[
        "Outline 223 x 123, corner radius 9.81, 1.98 mm high with the edge profile.",
        "Cut one opening for every pad, key and small light (opening_* of those pieces).",
        "Print the artwork into the material of the face, never as separate planes.",
    ],
    unknown=["thickness of the cover inside", "hole for the encoder shaft: hidden under the rim"],
)
P.part(
    "foot",
    "Rubber foot, stuck on",
    "foot",
    dict(dia=drw(12.62, "QSG", "width of the foot in the end view", 0.15), h=FOOT),
    dims=dict(
        bottom_dia=drw(9.30, "QSG", "flat that stands on the desk", 0.2), lip_h=drw(0.3, "QSG", "straight rim at the case", 0.1)
    ),
    look=dict(type="foot"),
    profile=dict(kind="revolve", rz=[[4.65, 0], [6.31, 2.97], [6.31, 3.27]], base="desk", c="drw", src="QSG", tol=0.15),
    material="rubber or polyurethane, self-adhesive",
    colour="#121214",
    finish="matt",
    detail=[
        "Drawn only from the end: 12.62 mm wide at the case, 9.30 mm at the desk. Round is taken because the size is that of the usual round stick-on foot (12.7 x 3.1 to 3.5 mm)."
    ],
    standard="rubber_feet_self_adhesive_3m",
    refs=[
        ("QSG", "end view: width, height, distance from front and rear"),
        ("BON", "four stuck-on rubber feet"),
        ("R03", "the feet stand in the shadow under the case"),
    ],
    build=["Turn the profile.", "Place four; y is measured, x is an estimate."],
    unknown=["round or square seen from below", "distance from the left and right end", "colour: never seen in light"],
)


def rounded_top(lean, r, h):
    """a cap: sides lean in by `lean` up to the start of a rounded edge of radius r"""
    return [[0, 0]] + [
        [round(lean + r * (1 - math.cos(a)), 3), round(h - r + r * math.sin(a), 3)]
        for a in (math.radians(v) for v in (0, 22.5, 45, 67.5, 90))
    ]


PADH, MODEH, KEYH = (
    photo(2.32, "T674+T679+T684", "top of the pad above the cover, three cameras", 0.1),
    photo(1.78, "T674+T679+R03", "top of the key above the cover", 0.1),
    photo(1.70, "T699+R03", "top of the key above the cover (1.65 to 1.80)", 0.1),
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=photo(30.37, "TH+T694", "cap, left to right; drawn 30.12", 0.1),
        d=photo(30.26, "TH+T694", "cap, rear to front; drawn 30.12", 0.15),
        h=PADH,
        corner_r=drw(1.36, "QSG", "corner seen from above", 0.1),
    ),
    dims=dict(
        opening_w=photo(30.62, "TH", "opening in the cover", 0.12),
        opening_d=photo(30.66, "TH", "opening in the cover", 0.15),
        opening_corner_r=drw(1.4, "QSG", "as the pad", 0.2),
        top_bevel=photo(0.75, "T694", "rounded top edge", 0.15),
        side_lean=photo(0.15, "T694", "sides move in from foot to edge", 0.08),
        light_spot_dia=photo(12, "R11+R10", "bright middle when lit, fading to the edge", 3),
    ),
    look=dict(
        type="performance_pad",
        photo_color=PADOFF,
        lit_colors=["#e8494a", "#fede52", "#4c7dbd", "#6cb762", "#c07cb3", "#71c8c5", "#ffffff"],
    ),
    profile=dict(
        kind="solids",
        solids=[dict(inset=rounded_top(0.15, 0.75, 2.32), w=30.37, d=30.26, r=1.36)],
        base="top face",
        c="photo",
        src="T694",
        tol=0.12,
    ),
    material="translucent milky plastic or silicone, one piece",
    colour=PADOFF,
    finish="satin, no print, no texture",
    light=dict(
        kind="RGB LED below the middle",
        where="the whole pad; brightest in a spot about 12 mm wide in the middle, milky toward the edge; the side walls glow too",
        off=PADOFF,
        modes="sampler yellow, slicer blue with a green marker, looped slicer green with blue, hot cues eight free colours, pad FX light purple, flips pink",
    ),
    motion=dict(
        kind="press", axis="z", travel_mm=est(0.3, "a pad that is felt by pressure and gives no click; travel not measured", 0.3)
    ),
    detail=[
        "Flat top, sharp corner radius 1.36 mm, softly rounded upper edge.",
        "Eight pads in two rows of four, pitch 36.0 mm both ways.",
    ],
    refs=[
        ("TH", "size and opening, lit"),
        ("R05", "switched off"),
        ("T694", "edge, side wall and height"),
        ("R11", "how the light spreads"),
        ("QSG", "places and corner"),
    ],
    build=[
        "Rounded box with the edge profile; translucent material with subsurface scattering.",
        "Light source below the middle, so that the middle is brightest.",
    ],
    unknown=["what holds the pad below the cover", "exact travel"],
)
P.part(
    "mode_key",
    "Mode key, wide (SAMPLER, SLICER, HOT CUE, HOT LOOP)",
    "button",
    dict(
        w=photo(30.05, "TH+T679", "cap; drawn 30.04", 0.1),
        d=photo(9.09, "TH+T679", "cap; drawn 9.17", 0.12),
        h=MODEH,
        corner_r=drw(1.17, "QSG", "corner seen from above", 0.1),
    ),
    dims=dict(
        opening_w=photo(30.78, "TH", "opening in the cover", 0.15),
        opening_d=photo(9.89, "TH", "opening in the cover", 0.15),
        opening_corner_r=drw(1.4, "QSG", "as the key", 0.3),
        window_w=photo(26.97, "TH+R05", "black window, flush with the top", 0.06),
        window_d=photo(5.94, "TH+R05", "black window", 0.06),
        window_corner_r=drw(0.25, "QSG", "corner of the window", 0.1),
        top_bevel=photo(1.0, "T679", "rounded upper edge", 0.2),
        side_lean=photo(0.16, "T679", "sides move in from foot to edge", 0.08),
    ),
    look=dict(type="button", style="framed", light="#ffffff", hole=dict(w=26.97, d=5.94), photo_color=MILK),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=rounded_top(0.16, 1.0, 1.78), w=30.05, d=9.09, r=1.17),
            dict(box=[26.97, 5.94, 0.06], r=0.25, at=[0, 0, 1.73], colour=FIELD),
        ],
        base="top face",
        c="photo",
        src="T679",
        tol=0.12,
    ),
    material="translucent milky plastic, black window printed or let in",
    colour=MILK,
    finish="satin frame, window slightly glossier",
    light=dict(
        kind="LED below",
        where="the whole milky frame with its sides, and the letters in the black window",
        off=MILK,
        letters_off="#8a949c",
    ),
    motion=dict(
        kind="press", axis="z", travel_mm=est(0.3, "clear click of a tact switch in the review; travel not measured", 0.2)
    ),
    detail=[
        "The black window leaves a milky frame 1.55 mm wide all round.",
        "Letters are clear in the black window and light with the frame.",
    ],
    refs=[
        ("TH", "size, window, words"),
        ("KEYS", "straight close-up"),
        ("R05", "switched off"),
        ("T679", "edge and height"),
        ("QSG", "places and corners"),
        ("R09", "SLICER lit"),
    ],
    build=[
        "Rounded box with the edge profile, milky material.",
        "Black window flush with the top face; cut the letters free so that the light comes through.",
    ],
    unknown=["switch below the key"],
)
P.part(
    "small_key",
    "Small key (1 to 4, MODE/CENSOR, SLIP, SYNC, SHIFT)",
    "button",
    dict(
        w=photo(14.23, "TH+T699", "cap; drawn 14.39", 0.1),
        d=photo(9.21, "TH+T699", "cap; drawn 9.42", 0.12),
        h=KEYH,
        corner_r=drw(1.21, "QSG", "corner seen from above", 0.1),
    ),
    dims=dict(
        opening_w=photo(14.75, "TH", "opening in the cover", 0.15),
        opening_d=photo(9.73, "TH", "opening in the cover", 0.15),
        opening_corner_r=drw(1.4, "QSG", "as the key", 0.3),
        window_w=photo(10.97, "TH+R05", "black window, flush with the top", 0.06),
        window_d=photo(6.01, "TH+R05", "black window", 0.06),
        window_corner_r=photo(0.3, "R05", "corner of the window", 0.1),
        top_bevel=photo(1.0, "T699", "rounded upper edge", 0.2),
        side_lean=photo(0.16, "T699", "sides move in from foot to edge", 0.08),
    ),
    look=dict(type="button", style="framed", light="#ffffff", hole=dict(w=10.97, d=6.01), photo_color=MILK),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=rounded_top(0.16, 1.0, 1.70), w=14.23, d=9.21, r=1.21),
            dict(box=[10.97, 6.01, 0.06], r=0.3, at=[0, 0, 1.65], colour=FIELD),
        ],
        base="top face",
        c="photo",
        src="T699",
        tol=0.12,
    ),
    material="translucent milky plastic, black window printed or let in",
    colour=MILK,
    finish="satin frame, window slightly glossier",
    light=dict(
        kind="LED below",
        where="the whole milky frame with its sides, and the letters in the black window",
        off=MILK,
        letters_off="#8a949c",
    ),
    motion=dict(
        kind="press", axis="z", travel_mm=est(0.3, "clear click of a tact switch in the review; travel not measured", 0.2)
    ),
    detail=[
        "The black window leaves a milky frame 1.6 mm wide all round.",
        "One cap shape for all eight keys, only the words differ.",
    ],
    refs=[
        ("TH", "size, window, words"),
        ("R05", "switched off"),
        ("T699", "edge and height, keys 1 to 4"),
        ("R11", "MODE, SLIP and SYNC lit"),
        ("QSG", "places and corners"),
        ("T694", "SHIFT key"),
    ],
    build=[
        "Rounded box with the edge profile, milky material.",
        "Black window flush with the top face; cut the letters free so that the light comes through.",
    ],
    unknown=["switch below the key"],
)
P.part(
    "light_window",
    "Small light window above and below the pads",
    "led",
    dict(
        w=photo(4.64, "R05+TH", "window", 0.1),
        d=photo(1.98, "R05+TH", "window", 0.1),
        h=photo(0.4, "T694+T679", "stands proud of the cover", 0.12),
    ),
    dims=dict(
        opening_w=drw(4.87, "QSG", "opening in the cover", 0.1),
        opening_d=drw(2.33, "QSG", "opening in the cover", 0.15),
        opening_corner_r=photo(0.25, "R05", "opening", 0.1),
        corner_r=photo(0.2, "R05", "window", 0.1),
    ),
    look=dict(type="led", shape="rect", color=LAMPOFF, lit_colors=["#0cbad7", "#fbaf2a"]),
    profile=dict(
        kind="solids", solids=[dict(box=[4.64, 1.98, 0.4], r=0.2, bevel=0.1)], base="top face", c="photo", src="R05", tol=0.12
    ),
    material="smoked translucent plastic",
    colour=LAMPOFF,
    finish="satin",
    light=dict(
        kind="LED below",
        where="the whole window",
        off=LAMPOFF,
        modes="blue #0cbad7 for one shot, toggle and hold; amber #fbaf2a for repeat and sync; by the maker's pictures",
    ),
    detail=[
        "Five in a row for each pad, pitch 6.28 mm, centred on the pad; the rear row stands behind the rear pads, the front row in front of the front pads."
    ],
    refs=[
        ("QSG", "openings and places"),
        ("R05", "switched off, straight"),
        ("T694", "they stand proud"),
        ("RGB", "lit"),
        ("TRK", "lit blue and amber"),
    ],
    build=["Small rounded box, 0.4 mm proud of the cover."],
    unknown=["whether the five windows of a pad are one moulded strip below the cover"],
)
CUTS = []
for i in range(12):
    a = math.radians(30 * i)
    CUTS.append(
        dict(
            cyl=[3.1, 11],
            at=[round(9.31 * math.cos(a), 3), round(9.31 * math.sin(a), 3), 4.4],
            axis=[round(-1.35 * math.cos(a), 4), round(-1.35 * math.sin(a), 4), 8.9],
            cut=True,
        )
    )
P.part(
    "encoder_knob",
    "Encoder knob with 12 finger scoops",
    "encoder",
    dict(
        dia=photo(17.2, "T699+T704", "over the ridges just above the rim", 0.15),
        h=photo(13.27, "T704+T699+R03", "top ring above the cover", 0.15),
        top_dia=photo(14.5, "T704+TH", "over the ridges at the upper edge", 0.2),
    ),
    dims=dict(
        ridge_foot_h=photo(3.1, "T699+T704", "where the ridges leave the coloured rim", 0.15),
        top_ring_outer_dia=photo(13.9, "T704", "flat ring on the top", 0.2),
        top_ring_inner_dia=photo(10.6, "T704+TH", "flat ring on the top", 0.2),
        dish_dia=photo(9.3, "TH+T704", "flat floor of the sunk middle", 0.2),
        dish_depth=photo(0.45, "T704", "floor below the ring, with a bevel all round", 0.15),
        scoops=photo(12, "TH+R05", "counted, every 30 degrees", 0),
        scoop_dia=photo(3.1, "TH+T704", "round grooves", 0.25),
        scoop_foot_h=photo(4.4, "T699+T704", "each groove ends in a small flat ledge", 0.3),
        scoop_axis_r_top=photo(7.96, "TH", "axis of the groove at the top ring", 0.15),
        scoop_axis_r_foot=photo(9.31, "T704", "axis of the groove at its ledge", 0.25),
    ),
    look=dict(type="encoder", style="fluted", cap_color="#1a1a1e", body_color="#1a1a1e"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [8.0, 0.9],
                    [8.0, 3.1],
                    [8.6, 3.1],
                    [7.25, 13.02],
                    [7.16, 13.19],
                    [6.93, 13.27],
                    [5.29, 13.27],
                    [4.64, 12.82],
                    [0, 12.82],
                ]
            )
        ]
        + CUTS,
        base="top face",
        c="photo",
        src="T704",
        tol=0.15,
    ),
    material="plastic",
    colour="#1a1a1e",
    finish="black, satin with a fine grain, no pointer, no print",
    detail=[
        "The ridges between the scoops lie on one straight cone from radius 8.60 at the rim to 7.25 below the top edge.",
        "Twelve round grooves, slightly leaning with the cone, open at the top and ending in a small ledge 4.4 mm above the cover.",
        "The top is a flat ring with a shallow dish in it. There is no pointer: the turning position does not matter.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        endless=True,
        press=True,
        travel_mm=est(0.5, "usual push way of a small push encoder; not measured", 0.3),
    ),
    mount="push fit on the encoder shaft (not seen)",
    standard="encoder_alps_ec11_vertical",
    refs=[
        ("T704", "side and top of the right knob"),
        ("T699", "side of the left knob"),
        ("TH", "plan with 12 scoops"),
        ("R12", "in the hand"),
        ("R04", "both knobs from the rear"),
        ("QSG", "places"),
    ],
    build=[
        "Turn the profile.",
        "Cut 12 cylinders of 3.1 mm along the leaning axis from the ledge upward.",
        "Round the ridge edges by about 0.2 mm.",
    ],
    unknown=["shaft", "clicks for each turn", "whether knob and coloured rim are one two-colour moulding"],
)
RIM = [[8.0, 0.9], [9.87, 0.9], [9.87, 1.7], [8.6, 3.1], [8.0, 3.1], [8.0, 0.9]]
for id, name, code, where in (
    ("rim_orange", "Coloured rim of the left encoder, orange", "#d8601a", "T699"),
    ("rim_blue", "Coloured rim of the right encoder, blue", "#0a9dc4", "T704"),
):
    P.part(
        id,
        name,
        "ring",
        dict(
            dia=photo(19.74, "T699+T704", "outer edge; drawn 19.67", 0.12),
            h=photo(3.1, "T699+T704", "upper edge above the cover", 0.15),
        ),
        dims=dict(
            foot_h=photo(0.9, "T699+T704", "gap between cover and rim", 0.2),
            side_h=photo(1.7, "T699+T704", "end of the upright side, then a flat cone up to the ridges", 0.15),
            inner_dia=est(16.0, "hidden under the knob: only the visible outside is measured", 2),
        ),
        look=dict(type="ring"),
        profile=dict(kind="revolve", rz=RIM, base="top face", c="photo", src=where, tol=0.15),
        material="solid coloured plastic",
        colour=code,
        finish="satin; NOT lit: it is just as bright on the unit that is switched off",
        detail=[
            "A flat collar below the knob: upright side 0.8 mm, then a cone that ends under the ridges.",
            "A dark gap of about 0.9 mm shows between rim and cover.",
        ],
        refs=[
            (where, "side view"),
            ("R04", "both rims, unit switched off"),
            ("TH", "seen from above"),
            ("RGB", "maker close-up"),
        ],
        build=["Turn the ring.", "Plain coloured material, no light."],
        unknown=["whether it turns with the knob (it looks like one piece with it)"],
        same_as="rim_orange" if id == "rim_blue" else None,
    )
USB = [[-3.855, -1.93], [3.855, -1.93], [3.855, -0.42], [3.3, 0.78], [3.3, 1.93], [-3.3, 1.93], [-3.3, 0.78], [-3.855, -0.42]]
USBI = [[-3.455, -1.53], [3.455, -1.53], [3.455, -0.5], [2.9, 0.62], [2.9, 1.53], [-2.9, 1.53], [-2.9, 0.62], [-3.455, -0.5]]
P.part(
    "usb_mini_b",
    "USB socket, mini-B",
    "socket",
    dict(w=drw(7.71, "QSG", "metal shell, wide side up", 0.1), hgt=drw(3.86, "QSG", "metal shell", 0.1)),
    dims=dict(
        inner_w=drw(6.91, "QSG", "opening", 0.1),
        inner_h=drw(3.07, "QSG", "opening", 0.1),
        tongue_w=drw(4.61, "QSG", "insert with the contacts", 0.15),
        tongue_h=drw(1.58, "QSG", "insert with the contacts", 0.15),
        narrow_w=photo(6.6, "R03", "lower part of the shell", 0.2),
        contacts=photo(5, "T699", "counted", 0),
    ),
    look=dict(type="socket", style="usb_mini_b"),
    profile=dict(
        kind="solids",
        base="upright face of the niche; x toward the player, y down, height outward",
        c="drw",
        src="QSG",
        tol=0.15,
        solids=[
            dict(xy=USB, holes=[USBI], h=5.0, at=[0, 0, -5.0], colour="#b4b7bb", metal=True),
            dict(xy=USB, h=0.3, at=[0, 0, -5.3], colour="#0b0b0c"),
            dict(box=[4.61, 1.58, 4.0], r=0.1, at=[0, 0.1, -5.0], colour="#c9ccd0"),
        ]
        + [dict(box=[0.3, 0.12, 3.6], at=[round(-1.6 + 0.8 * i, 2), 0.95, -5.0], colour="#c8a24a", metal=True) for i in range(5)],
    ),
    material="metal shell, light plastic insert, five gilt contacts",
    colour="#b4b7bb",
    finish="bright shell",
    detail=[
        "The shell is wide above and narrower below (the usual mini-B outline) and ends flush with the upright face of the niche.",
        "On the shop's unit both sockets and their words sit about 0.6 mm nearer the rear; the review unit agrees with the drawing.",
    ],
    refs=[("QSG", "shell, opening and insert"), ("R03", "straight view"), ("T699", "close-up from above"), ("GCL", "with plug")],
    build=["Shell as a thin tube with the outline, insert in the middle, dark behind it."],
    unknown=["how deep the socket is"],
)
P.part(
    "link_jack",
    "LINK socket, 3.5 mm jack",
    "socket",
    dict(
        dia=drw(5.76, "QSG", "round nose; 5.8 to 6.0 on the photos", 0.15),
        protrude=photo(0.55, "T699+R03", "the nose stands out of the niche face", 0.2),
    ),
    dims=dict(
        bore_dia=drw(3.46, "QSG", "hole for the plug", 0.1),
        case_hole_dia=photo(7.3, "R03+T699", "dark ring gap round the nose", 0.15),
    ),
    look=dict(type="socket", style="jack_3_5"),
    profile=dict(
        kind="solids",
        base="upright face of the niche",
        c="drw",
        src="QSG",
        tol=0.15,
        solids=[
            dict(
                rz=[[1.73, -5.0], [2.88, -5.0], [2.88, 0.45], [2.78, 0.55], [1.85, 0.55], [1.73, 0.43], [1.73, -5.0]],
                colour="#17171a",
            ),
            dict(cyl=[7.2, 0.3], at=[0, 0, -5.4], colour="#060607"),
        ],
    ),
    material="black plastic nose, metal springs inside",
    colour="#17171a",
    finish="satin",
    standard="jack_3_5_plain_samesky_sj1_353",
    detail=["Plain round nose without nut or thread in a hole of 7.3 mm, so a dark ring 0.7 mm wide shows round it."],
    refs=[("QSG", "nose and hole"), ("R03", "straight view"), ("T699", "close-up from above"), ("GCL", "with plug")],
    build=["Turn the ring, dark behind it."],
    unknown=["depth"],
)
P.part(
    "lock_slot",
    "Lock slot (Kensington)",
    "socket",
    dict(
        w=photo(6.95, "R04+T684", "opening", 0.15),
        hgt=photo(3.3, "R04+T684", "opening", 0.15),
        recess=est(3.0, "dark inside on every photo; the depth of a lock slot is not visible", 2),
    ),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[6.9, 3.2, 0.2], at=[0, 0, -3.2], colour="#050506")],
        base="leaning rear wall",
        c="photo",
        src="R04",
        tol=0.2,
    ),
    material="opening in the plastic wall",
    colour="#050506",
    finish="dark hole with sharp edges",
    standard="kensington_slot",
    detail=["A plain slot straight in the wall, no metal plate to be seen."],
    refs=[("R04", "opening and place"), ("T684", "opening and place, second unit"), ("BA", "maker picture")],
    build=["Cut it through the rear wall; leave it dark behind."],
    unknown=["what is behind it"],
)
P.part(
    "link_cable",
    "Link cable with two 3.5 mm plugs (in the box)",
    "cable",
    dict(
        dia=photo(2.9, "AB2+CABLES", "cable", 0.4), h=est(60, "only a short piece is shown here; the length is not published", 60)
    ),
    dims=dict(
        plug_body_len=photo(14.8, "AB2", "from the wall to the ribbed end", 1.2),
        plug_body_w=photo(6.5, "AB2", "6 to 7", 0.8),
        strain_relief_len=photo(11.5, "AB2", "ribbed end", 1.2),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        base="lies on its side; x from the plug tip to the cable",
        c="photo",
        src="AB2",
        tol=1.0,
        solids=[
            dict(cyl=[3.5, 14.0], at=[-14, 0, 3.3], axis=[1, 0, 0], colour="#c4c6c9", metal=True),
            dict(cyl=[6.5, 14.8], at=[0, 0, 3.3], axis=[1, 0, 0]),
            dict(cyl=[4.4, 11.5], at=[14.8, 0, 3.3], axis=[1, 0, 0]),
            dict(path=[[26.3, 0, 3.3], [40, 0, 2.2], [60, 4, 1.5]], dia=2.9),
        ],
    ),
    material="black PVC, metal plug",
    colour="#141416",
    finish="matt, plug body with a diamond-shaped grip, ribbed strain relief",
    detail=["Both ends are the same."],
    refs=[("AB2", "both plugs and the cable"), ("CABLES", "both plugs"), ("SPEC", "3.5 mm link cable in the box")],
    build=["Plug, grip body, ribbed end, cable. Loose piece: left off in the normal view."],
    unknown=["length"],
)
P.part(
    "usb_cable",
    "USB cable, two A plugs to one mini-B plug (in the box)",
    "cable",
    dict(
        dia=photo(3.5, "R09+R10", "cable at the plug", 0.8),
        h=est(60, "only a short piece is shown here; the length is not published", 60),
    ),
    dims=dict(
        plug_w=drw(6.8, "QSG", "fits the drawn opening of the socket (6.91)", 0.2),
        plug_h=drw(3.0, "QSG", "fits the drawn opening of the socket (3.07)", 0.2),
        body_len=photo(20, "R10", "moulded body behind the plug", 4),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        base="lies on its side; x from the plug tip to the cable",
        c="photo",
        src="R10",
        tol=3.0,
        solids=[
            dict(box=[6.0, 6.8, 3.0], at=[-3.0, 0, 2.5], colour="#b4b7bb", metal=True),
            dict(box=[20, 10.5, 7.5], r=1.5, bevel=1.0, at=[10, 0, 0.3]),
            dict(path=[[20, 0, 4.0], [40, 0, 2.5], [60, -4, 1.8]], dia=3.5),
        ],
    ),
    material="black PVC, metal plugs",
    colour="#141416",
    finish="matt",
    detail=["The other end splits into two USB-A plugs (review: a double-A to mini-B cable)."],
    refs=[("BON", "double-A to mini-B cable"), ("R10", "plugged in"), ("R09", "plugged in"), ("AB2", "maker picture")],
    build=["Loose piece: left off in the normal view."],
    unknown=["length", "shape of the plug bodies in detail"],
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
at = lambda x, y, tol=0.2: (drw(x, "QSG", "centre on the drawing", tol), drw(y, "QSG", "centre on the drawing", tol))
SEEN = "centred on the pads below it, as on both real units; the maker's drawing has the mode keys 0.3 to 0.5 mm further right"
MX, MY = float(W) / 2, float(D) / 2
P.place("bottom_case", "body", MX, MY, FOOT)
P.place("top_cover", "cover", MX, MY, SEAM, parent="body")
for n, x in (("left", 21.94), ("right", 223 - 21.94)):
    for m, y in (("rear", 21.94), ("front", 101.06)):
        P.place(
            "foot",
            f"foot_{n}_{m}",
            est(x, "not visible anywhere: taken as far from the end as the foot is drawn from the front and rear edge", 12),
            drw(y, "QSG", "end view", 0.2),
            0,
            parent="body",
        )
COL, ROW = (57.43, 93.44, 129.44, 165.45), (56.73, 92.74)
MODES = (
    ("sampler", "SAMPLER", "PAD FX", "Sampler mode; again: pad FX", "#f7a04a"),
    ("slicer", "SLICER", "LOOPED SLICER", "Slicer mode; again: looped slicer", "#b07cf0"),
    ("hotcue", "HOT CUE", "FLIP", "Hot cue mode; again: flip", "#e62d3b"),
    ("hotloop", "HOT LOOP", "MANUAL LOOP", "Hot loop mode; again: manual loop", "#49abff"),
)
for x, (id, word, below, name, lit) in zip(COL, MODES):
    P.put(
        "mode_key",
        f"modes.{id}",
        (photo(x, "TH+R05", SEEN, 0.2), photo(20.6, "TH+R05", SEEN, 0.15)),
        "modes",
        name,
        label=word,
        sublabel=below,
        cap_text=word,
        light=lit,
        manual_ref="1",
    )
KY = (46.38, 65.41, 84.45, 103.48)
for i, (y, below) in enumerate(zip(KY, ("REC", "ON", "LOOP", "START"))):
    P.put(
        "small_key",
        f"left.key_{i + 1}",
        at(25.98, y),
        "left",
        f"Bank or deck {i + 1}; with SHIFT: flip {below.lower()}, output {'ABCD'[i]}",
        label=str(i + 1),
        sublabel=below,
        cap_text=str(i + 1),
        light="#ee3a48",
        manual_ref="2",
    )
for y, (id, word, below, name, lit, ref) in zip(
    KY,
    (
        ("mode", "MODE / CENSOR", "RELATIVE", "Play mode of the sampler, censor; with SHIFT: relative", "#3f9bff", "3"),
        ("slip", "SLIP", "INTERNAL", "Repeat of the sampler, slip; with SHIFT: internal", "#f58b2c", "4"),
        ("sync", "SYNC", "SYNC OFF", "Sync; with SHIFT: sync off", "#10b15a", "5"),
        ("shift", "SHIFT", None, "Shift: second functions, printed in grey", "#ffffff", "6"),
    ),
):
    kw = dict(sublabel=below) if below else {}
    P.put("small_key", f"right.{id}", at(197.19, y), "right", name, label=word, cap_text=word, light=lit, manual_ref=ref, **kw)
SIGNS = ("one shot (dotted arrow)", "toggle (line between two bars)", "hold (arrow to a bar)", "repeat (open loop)", "sync (S)")
for r, (y, yl) in enumerate(zip(ROW, (35.0, 114.66))):
    for c, x in enumerate(COL):
        n = 4 * r + c + 1
        P.put("pad", f"pads.pad_{n}", at(x, y), "pads", f"Pad {n}", manual_ref="7")
        for k in range(5):
            P.put(
                "light_window",
                f"pads.pad_{n}_light_{k + 1}",
                at(round(x + 0.06 + 6.28 * (k - 2), 2), yl),
                "pads",
                f"Pad {n}, light {k + 1}: {SIGNS[k]}",
            )
for id, x, rim, name, words, ref in (
    (
        "left.trax",
        25.89,
        "rim_orange",
        "TRAX encoder: browse, press to load; with SHIFT back, sampler volume",
        ("TRAX", "LOAD"),
        "8",
    ),
    (
        "right.loop",
        197.19,
        "rim_blue",
        "LOOP encoder: loop size, press to set; with SHIFT loop shift, loop roll",
        ("LOOP SIZE", "LOOP SET"),
        "9",
    ),
):
    X, Y = at(x, 20.58, 0.4)
    P.put("encoder_knob", id, (X, Y), id.split(".")[0], name, label=words[0], sublabel=words[1], manual_ref=ref)
    P.place(rim, id + "_rim", X, Y, 0, parent=id, on_top=True)
niche = dict(face="left", face_x=NX)
P.put(
    "usb_mini_b",
    "left_wall.usb",
    (drw(USB_Y, "QSG", "end view", 0.3), drw(USB_Z, "QSG", "end view", 0.3)),
    "left_wall",
    "USB, mini-B: power and MIDI",
    label="USB",
    **niche,
)
P.put(
    "link_jack",
    "left_wall.link",
    (drw(LNK_Y, "QSG", "end view", 0.3), drw(LNK_Z, "QSG", "end view", 0.2)),
    "left_wall",
    "LINK: 3.5 mm cable to a second Neon",
    label="LINK",
    **niche,
)
P.put(
    "lock_slot",
    "rear_wall.lock",
    (photo(LOCK_X, "R04+T684", "two units: 32.9 and 33.3", 0.35), photo(LOCK_Z, "R04", "11.1 to 14.4 above the desk", 0.25)),
    "rear_wall",
    "Lock slot",
    face="rear",
    face_y=wall(LOCK_Z),
)
P.place("link_cable", "box.link_cable", -60.0, LNK_Y, 0, shown=False, note="loose in the box")
P.place("usb_cable", "box.usb_cable", -60.0, USB_Y - 25, 0, shown=False, note="loose in the box")


# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
def box_(x0, y0, x1, y1, src="TH+R05", tol=0.12, name="read on the flattened photo", raw=False):
    """a box read on the flat photo, carried into the frame of the drawing; raw: it already counts from there"""
    x, y, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    if not raw:
        x, y, w, h = mx(x, y), my(x, y), w * SX, h * SY
    return Shape(dict(x0=x - w / 2, y0=y - h / 2, x1=x + w / 2, y1=y + h / 2, x=x, y=y, w=w, h=h), src, "photo", tol, name)


spot = lambda x, y, raw=False: [round(x, 2), round(y, 2)] if raw else [round(mx(x, y), 2), round(my(x, y), 2)]


def word(text, box, color=WHITE, turn=0, raw=False, **kw):
    """box = what the word covers on the panel. turn 90: reads downward, 270: reads upward. A turned word is given as its unturned box round the
    same middle plus rot_deg (clockwise), and `covers` = the place it really covers."""
    b = box_(*box, raw=raw)
    if turn:
        L, T = float(b.h), float(b.w)
        x, y = float(b.x), float(b.y)
        kw.update(rot_deg=turn, covers=[round(float(v), 2) for v in b.rect], reads="downward" if turn == 90 else "upward")
        b = Shape(dict(x0=x - L / 2, y0=y - T / 2, x1=x + L / 2, y1=y + T / 2, x=x, y=y, w=L, h=T), b.src, "photo", b.tol, b.name)
    P.text(text, b, color=color, **kw)


rect = lambda *b, raw=False: [round(float(v), 2) for v in box_(*b, raw=raw).rect]
fill = lambda b, color=GREY, r=0.35, **kw: P.print("printed_box", rect(*b), "TH+R05", color=color, corner_r=r, r=r, **kw)
bar = lambda b, color=WHITE, raw=False, **kw: P.print("printed_line", rect(*b, raw=raw), "TH+R05", color=color, **kw)


def ring(cx, cy, r, line, color, a0=0, a1=360, raw=False, **kw):
    """part of a circle: r = outer radius, degrees clockwise from the rear edge"""
    cx, cy = spot(cx, cy, raw)
    P.print(
        "printed_arc",
        [round(v, 2) for v in (cx - r, cy - r, cx + r, cy + r)],
        "TH+R05",
        centre=[cx, cy],
        r_outer=r,
        arcs=[dict(a0=a0, a1=a1, w0=line, w1=line)],
        r=round(r - line / 2, 3),
        from_deg=a0,
        to_deg=a1,
        line_mm=line,
        color=color,
        **kw,
    )


def push(cx, cy, r, line, dot, color, **kw):
    """the sign for pressing a knob: a ring with a dot in it"""
    ring(cx, cy, r, line, color, what="sign: press the knob", **kw)
    P.print(
        "printed_dots",
        rect(cx - dot / 2, cy - dot / 2, cx + dot / 2, cy + dot / 2),
        "TH+R05",
        points=[spot(cx, cy)],
        dot_mm=dot,
        color=color,
        **kw,
    )


def tri(way, b, color, **kw):
    P.print("printed_icon", rect(*b), "TH+R05", icon=f"arrow_{way}", color=color, **kw)


# dotted fields: all dots 0.57 mm
def field(name, x0, px, nx, y0, py, ny, skip=(), what=""):
    pts, rows = [], []
    for j in range(ny):
        row = ""
        for i in range(nx):
            off = any(i0 <= i <= i1 and j0 <= j <= j1 for i0, i1, j0, j1 in skip)
            row += "." if off else "o"
            if not off:
                pts.append(spot(x0 + px * i, y0 + py * j))
        rows.append(row)
    P.print(
        "printed_dots",
        rect(x0 - 0.285, y0 - 0.285, x0 + px * (nx - 1) + 0.285, y0 + py * (ny - 1) + 0.285),
        "TH+R05",
        points=pts,
        dot_mm=0.57,
        color=DOT,
        what=what,
        grid=dict(
            name=name,
            first=spot(x0, y0),
            last=spot(x0 + px * (nx - 1), y0 + py * (ny - 1)),
            pitch=[round(px * SX, 4), round(py * SY, 4)],
            columns=nx,
            rows=ny,
            left_out=[dict(columns=[a, b], rows=[c, d]) for a, b, c, d in skip],
        ),
    )


KEYCOLS = ((3, 33), (39, 69), (75, 105), (111, 141))
SKIP = [(a, b, 11, 23) for a, b in KEYCOLS] + [
    (34, 37, 13, 21),
    (107, 108, 11, 23),
    (13, 23, 24, 27),
    (43, 65, 24, 27),
    (87, 93, 24, 27),
    (116, 136, 24, 27),
]
field(
    "PERFORMANCE MODE",
    39.227,
    1.00155,
    145,
    7.488,
    0.7811,
    29,
    SKIP,
    "field behind the mode keys; left out: the four keys, the VEL box, QUANT and the four words below the keys",
)
field("BANK / DECK", 6.393, 0.7825, 9, 41.774, 0.9783, 69, (), "strip at the left; the white words are printed over the dots")
field(
    "SAMPLER / CONTROL",
    210.018,
    0.7778,
    9,
    41.553,
    0.979,
    69,
    (),
    "strip at the right; the white words are printed over the dots",
)
bar((42.32, 11.82, 78.36, 12.74))
bar((144.26, 11.82, 180.34, 12.64))
word("PERFORMANCE MODE", (86.81, 10.40, 135.79, 14.27), weight="medium")
word(
    "BANK / DECK",
    (7.27, 60.54, 11.94, 89.48),
    turn=270,
    weight="medium",
    parts=dict(DECK=[60.1, 72.1], slash=[73.2, 75.4], BANK=[76.3, 89.1]),
)
word(
    "SAMPLER / CONTROL",
    (210.62, 50.55, 215.64, 99.10),
    turn=90,
    weight="medium",
    parts=dict(SAMPLER=[50.15, 72.4], slash=[73.2, 75.7], CONTROL=[76.4, 98.7]),
)
# round the left encoder
word("<", (19.80, 3.65, 20.76, 5.21), weight="bold")
word("TRAX", (21.65, 3.42, 28.59, 5.38), weight="bold")
word(">", (29.52, 3.62, 30.48, 5.19), weight="bold")
push(15.49, 7.50, 1.08, 0.55, 0.70, WHITE)
word("LOAD", (16.95, 6.45, 23.76, 8.41), weight="bold")
fill((24.56, 5.68, 36.83, 9.18))
push(26.88, 7.51, 1.08, 0.26, 0.50, DARK)
word("BACK", (28.36, 6.44, 35.52, 8.46), DARK, weight="medium", on_box=True)
fill((14.32, 31.78, 36.88, 35.10))
word("-SAMPLER VOL+", (15.03, 32.49, 36.16, 34.39), DARK, weight="medium", on_box=True)
fill((15.78, 35.43, 17.92, 37.56), GREYW, 0.1, what="sign: a pad (hold a pad and turn)")
word("+", (18.49, 36.0, 19.51, 37.04), GREYW, weight="bold")
ring(21.0, 36.51, 1.03, 0.48, GREYW, what="sign: the knob")
word("SLOT VOL", (23.15, 35.60, 35.36, 37.52), GREYW, weight="bold")
# round the right encoder
word("<", (188.52, 3.82, 189.54, 5.42), weight="bold")
word("LOOP SIZE", (190.43, 3.68, 204.01, 5.74), weight="bold")
word(">", (204.91, 3.97, 205.93, 5.59), weight="bold")
push(190.52, 7.48, 1.02, 0.52, 0.68, WHITE)
word("LOOP SET", (192.21, 6.53, 204.75, 8.57), weight="bold")
fill((187.22, 31.72, 207.01, 37.86))
word("<", (188.44, 32.65, 189.31, 34.17), DARK, on_box=True)
word("LOOP SHIFT", (190.10, 32.44, 203.90, 34.31), DARK, on_box=True)
word(">", (204.80, 32.60, 205.78, 34.12), DARK, on_box=True)
push(189.96, 36.22, 1.02, 0.25, 0.48, DARK)
word("LOOP ROLL", (191.35, 35.23, 205.08, 37.10), DARK, on_box=True)
# grey boxes below the small keys
for b, t, w in (
    ((18.04, 52.04, 33.16, 54.62), "REC", (22.95, 52.40, 28.20, 54.35)),
    ((18.04, 71.08, 33.16, 73.68), "ON", (23.72, 71.34, 27.52, 73.42)),
    ((18.06, 90.10, 33.16, 92.68), "LOOP", (21.93, 90.34, 29.27, 92.42)),
    ((18.06, 109.18, 33.18, 111.79), "START", (21.20, 109.45, 30.00, 111.52)),
    ((189.56, 51.65, 204.67, 54.58), "RELATIVE", (191.44, 52.23, 202.78, 53.98)),
    ((189.62, 70.69, 204.73, 73.65), "INTERNAL", (191.23, 71.29, 203.11, 73.02)),
    ((189.65, 89.72, 204.79, 92.72), "SYNC OFF", (191.52, 90.33, 202.96, 92.12)),
):
    fill(b, r=0.2)
    word(t, w, DARK, weight="medium", on_box=True)
# output letters A to D with the line between them
for t, b, o, w in (
    ("A", (36.20, 42.50, 38.49, 48.40), (36.45, 42.94, 38.22, 47.92), (36.43, 48.81, 38.22, 50.47)),
    ("B", (36.20, 61.70, 38.47, 67.55), (36.45, 62.13, 38.24, 67.09), (36.41, 68.02, 38.22, 69.50)),
    ("C", (36.17, 80.70, 38.47, 86.53), (36.43, 81.13, 38.22, 86.07), (36.39, 87.06, 38.25, 88.50)),
    ("D", (36.17, 99.70, 38.49, 105.60), (36.45, 100.16, 38.22, 105.12), (36.43, 106.05, 38.22, 107.55)),
):
    fill(b, GREYW, 0.2)
    word("OUT", o, DARK, 270, on_box=True)
    word(t, w, GREYW, 270, weight="bold")
for y0, y1 in ((50.98, 61.12), (70.03, 80.15), (89.03, 99.13)):
    bar((37.20, y0, 37.45, y1), GREYW)
# slicer parameters P1 and P2 with arrows
for b, t, w, up, dn in (
    (
        (38.55, 73.62, 42.35, 76.55),
        "P1",
        (39.27, 74.18, 41.60, 76.03),
        (39.65, 70.80, 41.24, 72.17),
        (39.65, 78.06, 41.24, 79.43),
    ),
    (
        (180.30, 73.47, 184.10, 76.37),
        "P2",
        (180.60, 73.97, 183.79, 75.89),
        (181.48, 70.64, 182.95, 71.95),
        (181.48, 77.90, 182.98, 79.21),
    ),
):
    fill(b, GREYW, 0.3)
    word(t, w, DARK, on_box=True)
    tri("up", up, GREYW)
    tri("down", dn, GREYW)
# grey words at the pads
word("ACTIVE", (73.26, 41.84, 75.05, 50.68), GREYW, 90, weight="bold")
word("SAVE", (145.39, 41.72, 147.18, 47.89), GREYW, 90, weight="bold")
tri("up", (181.68, 41.58, 183.22, 42.95), GREYW)
word("SLOT", (181.66, 44.00, 183.24, 49.25), GREYW, 90, weight="bold")
word("IN", (73.30, 106.28, 75.08, 108.55), GREYW, 90, weight="bold")
word("OUT", (109.30, 103.64, 111.12, 108.55), GREYW, 90, weight="bold")
word("RELOOP/EXIT", (145.28, 92.32, 147.47, 108.61), GREYW, 90, weight="bold")
word("SLOT", (181.78, 100.66, 183.36, 105.93), GREYW, 90, weight="bold")
tri("down", (181.82, 107.00, 183.36, 108.38), GREYW)
# words below the mode keys, VEL and QUANT
for t, b in (
    ("PAD FX", (52.21, 26.49, 62.23, 28.60)),
    ("LOOPED SLICER", (82.15, 26.51, 104.42, 28.66)),
    ("FLIP", (126.28, 26.49, 132.39, 28.58)),
    ("MANUAL LOOP", (155.08, 26.35, 175.75, 28.49)),
):
    word(t, b, GREYW, weight="bold")
fill((73.20, 17.20, 76.20, 24.20), GREYW, 0.2)
word("VEL", (73.91, 18.72, 75.47, 22.76), DARK, 270, on_box=True)
word("QUANT", (145.71, 16.09, 147.27, 23.46), GREYW, 270, weight="bold")
fill((146.78, 23.65, 147.27, 25.48), GREYW, 0.02, what="sign: a key, its foot (reads upward)")
fill((146.45, 23.92, 146.80, 25.22), GREYW, 0.02, what="sign: a key, its cap (reads upward)")
# five white signs at every pad; the shapes were read at pad 1 (rear row) and pad 5 (front row), the others lie at these offsets
for row, ys, Y in ((0, (0.0, 0.12, 0.08, -0.04), 38.23), (1, (0.0, 0.10, 0.08, 0.12), 111.51)):
    for c, dy in enumerate(ys):
        dx, y = COL[c] - COL[0] + (0.02 if c else 0) - (0.06 if row else 0), Y + dy
        kw = dict(pad=4 * row + c + 1)
        bar((42.47 + dx, y - 0.74, 42.90 + dx, y + 0.74), **kw)
        P.print(
            "printed_dots",
            rect(43.07 + dx, y - 0.3, 45.13 + dx, y + 0.3),
            "TH+R05",
            points=[spot(v + dx, y) for v in (43.37, 44.08, 44.83)],
            dot_mm=0.6,
            color=WHITE,
            **kw,
        )
        bar((45.30 + dx, y - 0.27, 45.95 + dx, y + 0.27), **kw)
        tri("right", (45.85 + dx, y - 0.63, 46.98 + dx, y + 0.63), WHITE, **kw)
        bar((48.72 + dx, y - 0.72, 49.13 + dx, y + 0.76), **kw)
        bar((49.10 + dx, y - 0.19, 52.98 + dx, y + 0.21), **kw)
        bar((52.95 + dx, y - 0.70, 53.36 + dx, y + 0.77), **kw)
        bar((54.92 + dx, y - 0.72, 55.33 + dx, y + 0.80), **kw)
        bar((55.30 + dx, y - 0.17, 58.20 + dx, y + 0.23), **kw)
        tri("right", (58.15 + dx, y - 0.58, 59.35 + dx, y + 0.70), WHITE, **kw)
        bar((59.17 + dx, y - 0.72, 59.60 + dx, y + 0.80), **kw)
        ring(63.52 + dx, y - 0.08, 1.62, 0.62, WHITE, 40, 303, what="open loop, open at the rear", **kw)
        q = [(61.92, -1.41), (63.15, -1.41), (62.98, -0.62), (62.52, -0.12), (61.95, -0.30)]
        P.print(
            "printed_shape",
            rect(61.92 + dx, y - 1.41, 63.15 + dx, y - 0.12),
            "TH+R05",
            points=[spot(a + dx, y + b) for a, b in q],
            color=WHITE,
            what="arrow head at the left end of the loop, filled outline",
            **kw,
        )
        word("S", (68.79 + dx, y - 1.28, 70.69 + dx, y + 1.50), weight="bold", **kw)
# words in the black windows of the keys: clear letters, they light with the frame
KW = "#8a949c"
MIDDLE = dict(
    sampler=(COL[0], 20.6),
    slicer=(COL[1], 20.6),
    hotcue=(COL[2], 20.6),
    hotloop=(COL[3], 20.6),
    k1=(25.98, KY[0]),
    k2=(25.98, KY[1]),
    k3=(25.98, KY[2]),
    k4=(25.98, KY[3]),
    mode=(197.19, KY[0]),
    slip=(197.19, KY[1]),
    sync=(197.19, KY[2]),
    shift=(197.19, KY[3]),
)
for t, k, on, b in (
    ("SAMPLER", "sampler", "modes.sampler", (-7.57, -1.15, 7.57, 1.15)),
    ("SLICER", "slicer", "modes.slicer", (-5.58, -1.15, 5.58, 1.15)),
    ("HOT CUE", "hotcue", "modes.hotcue", (-6.70, -1.15, 6.70, 1.15)),
    ("HOT LOOP", "hotloop", "modes.hotloop", (-7.82, -1.16, 7.82, 1.16)),
    ("1", "k1", "left.key_1", (-0.41, -1.12, 0.41, 1.12)),
    ("2", "k2", "left.key_2", (-0.83, -1.12, 0.83, 1.12)),
    ("3", "k3", "left.key_3", (-0.85, -1.12, 0.85, 1.12)),
    ("4", "k4", "left.key_4", (-0.95, -1.10, 0.95, 1.10)),
    ("MODE", "mode", "right.mode", (-4.38, -2.52, 4.38, -0.27)),
    ("CENSOR", "mode", "right.mode", (-4.99, 0.79, 4.99, 2.54)),
    ("SLIP", "slip", "right.slip", (-2.67, 0.84, 2.67, 2.62)),
    ("SYNC", "sync", "right.sync", (-4.13, -1.16, 4.13, 1.16)),
    ("SHIFT", "shift", "right.shift", (-4.58, -1.15, 4.58, 1.15)),
):
    x, y = MIDDLE[k]
    word(
        t,
        (x + b[0], y + b[1], x + b[2], y + b[3]),
        KW,
        raw=True,
        level=1.78 if on.startswith("modes") else 1.70,
        on_cap=True,
        on=on,
        weight="medium",
    )
for k, b in (("mode", (-4.99, 0.13, 4.99, 0.42)), ("slip", (-4.98, 0.20, 4.98, 0.50))):
    x, y = MIDDLE[k]
    bar((x + b[0], y + b[1], x + b[2], y + b[3]), KW, raw=True, level=1.70, on_cap=True, on="right." + k)
x, y = MIDDLE["slip"]
ring(
    x,
    y - 1.34,
    1.40,
    0.40,
    KW,
    40,
    303,
    raw=True,
    level=1.70,
    on_cap=True,
    on="right.slip",
    what="open loop, open at the rear, arrow head at its left end",
)
# walls. front: [x0, z0, x1, z1]; rear: x as on the top, read from behind it runs the other way; left: [y0, z0, y1, z1]
P.brand(rect(5.98, 8.0, 11.91, 32.08), "TH+R05", "partner logo, white, reads upward")
P.brand(rect(189.74, 112.94, 216.49, 117.46), "TH+R05", "maker logo, white; first edition with a box round it")
P.brand(
    [35.2, 7.0, 75.65, 13.65],
    "R02+T674",
    "maker logo, white; first edition with a box round it, edition sold now without the box, about x 36 to 75, z 7.6 to 13",
    face="front",
)
P.brand([163.5, 7.1, 190.3, 13.85], "R02+T674", "partner logo, white", face="front")
P.brand([147.3, 6.95, 188.2, 13.6], "R04+T684", "maker logo, white; first edition with a box round it", face="rear")
# the word NEON on the rear wall is outline lettering: closed lines of 0.4 mm, cyan
sh = lambda L: [[round(111.5 + SX * (a - 0.13 - 111.5), 2), b] for a, b in L]
ell = lambda cx, cz, rx, rz: [
    [round(cx + rx * math.sin(math.radians(a)), 2), round(cz + rz * math.cos(math.radians(a)), 2)] for a in range(0, 361, 12)
]
N1 = [
    (75.45, 13.2),
    (73.55, 13.2),
    (71.75, 10.1),
    (71.75, 13.2),
    (69.90, 13.2),
    (69.90, 7.15),
    (71.75, 7.15),
    (73.65, 10.4),
    (73.65, 7.15),
    (75.45, 7.15),
    (75.45, 13.2),
]
E1 = [
    (69.35, 13.2),
    (64.30, 13.2),
    (64.30, 11.65),
    (67.45, 11.65),
    (67.45, 10.9),
    (64.50, 10.9),
    (64.50, 9.45),
    (67.45, 9.45),
    (67.45, 8.75),
    (64.05, 8.75),
    (64.05, 7.15),
    (69.35, 7.15),
    (69.35, 13.2),
]
N2 = [(a - 18.52, b) for a, b in N1]
P.text(
    "NEON",
    Shape(
        dict(x0=51.15, y0=6.8, x1=75.65, y1=13.5, x=63.4, y=10.15, w=24.5, h=6.7),
        "R04+T704+T684",
        "photo",
        0.25,
        "two units, three cameras",
    ),
    face="rear",
    color="#6fcfd2",
    style="outline",
    line_mm=0.4,
    outlines=[sh(N1), sh(E1), ell(60.61, 10.15, 3.09, 3.15), ell(60.61, 10.15, 1.25, 1.65), sh(N2)],
    note="only the contour lines are printed, the inside of the letters is wall; outlines = middle of the 0.4 mm line, [x, z]; read from behind the word runs from x 75.6 to 51.2",
)
LK = [25.8, 11.1, 28.75, 14.55]
P.print(
    "printed_box",
    LK,
    "R04+T684",
    face="rear",
    color=WHITE,
    corner_r=0.35,
    r=0.35,
    what="lock sign, lying on its side: the body, next to the slot; the shackle points away from the slot",
)
P.text(
    "K",
    Shape(
        dict(x0=26.2, y0=11.85, x1=28.0, y1=13.85, x=27.1, y=12.85, w=1.8, h=2.0),
        "R04+T684",
        "photo",
        0.2,
        "letter in the lock sign",
    ),
    face="rear",
    color="#1b1b1f",
    rot_deg=90,
    on_box=True,
    covers=[26.2, 11.85, 28.0, 13.85],
    note="dark letter in the white body, turned a quarter: its upright stroke runs level along the upper edge",
)
P.print(
    "printed_arc",
    [24.3, 11.4, 27.3, 14.4],
    "R04+T684",
    face="rear",
    centre=[25.8, 12.9],
    r_outer=1.45,
    arcs=[dict(a0=180, a1=360, w0=0.72, w1=0.72)],
    r=1.09,
    from_deg=180,
    to_deg=360,
    line_mm=0.72,
    color=WHITE,
    what="lock sign: the shackle, half a ring at the lower x side of the body",
)
LEFTW = "#c3cbd1"
for t, a in (("USB", (18.62, 7.22, 24.39, 9.22)), ("LINK", (30.97, 7.23, 37.12, 9.21))):
    P.text(
        t,
        Shape(
            dict(x0=a[0], y0=a[1], x1=a[2], y1=a[3], x=(a[0] + a[2]) / 2, y=(a[1] + a[3]) / 2, w=a[2] - a[0], h=a[3] - a[1]),
            "QSG+R03",
            "drw",
            0.3,
            "end view",
        ),
        face="left",
        color=LEFTW,
        weight="medium",
        face_x=NX,
        note="on the upright face of the niche",
    )

# ---- 6. proof and words ------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TH", "work/flat.json", note="Shop's straight photo of a first-edition unit.")
for k, n in (
    ("T674", "front right"),
    ("T679", "front left"),
    ("T684", "rear, high"),
    ("T694", "front right corner"),
    ("T699", "left end"),
    ("T704", "rear, right corner"),
    ("R02", "front, low"),
    ("R03", "left end, low"),
    ("R04", "rear, low"),
    ("PP", "front right"),
    ("AB1", "front left"),
):
    f = f"work/case-{k}.json"
    if os.path.exists(f"{P.raw}/{f}"):
        c = load(f"{P.raw}/{f}", {})
        P.camera_file(
            k,
            f,
            name=(
                f"Maker picture {k}, {n}" if k in ("PP", "AB1") else f"{'Shop' if k[0] == 'T' else 'Review'} photo {k[1:]}, {n}"
            ),
            note=(f"lens bend k1 = {c['k1']:.3f}: straighten the picture with it first" if c.get("k1") else None),
        )
P.gaps = [
    "Bottom: no picture of the underside was found (maker, shops, review, Serato, VirtualDJ, DJ sites; Reverb, zZounds and the web search refused us). In words only, from the review: six countersunk screws, two stickers, four stuck-on rubber feet. Missing: places and size of the screws, the stickers and their text, distance of the feet from the left and right end, their outline from below.",
    "Inside: no picture, no service manual, no exploded view, no spare parts found. Missing: wall thickness, boards, switches, encoder type, fixing of pads and keys.",
    "Height: the maker states 16.1 mm. That is the case without its feet (15.84 on the maker's drawing); with feet the top face is 19.11 mm above the desk, and 32.4 mm to the top of the encoders.",
    "Places: pads, keys and lights are where the maker's drawing has them (two real units agree within 0.1 mm among themselves); against the outline of the case they read 0.2 mm nearer the rear. The left encoder of the shop's unit stands 0.5 mm further right than drawn, which is the play of its shaft.",
    "Edition sold now: known from the maker's pictures only. Its logo zones on the walls are read from those (about +-0.5 mm); all other printing was compared by eye and is the same.",
    "Left sockets: the review unit agrees with the drawing, on the shop's unit both sockets and words sit about 0.6 mm nearer the rear. The drawing is used.",
    "Cables: lengths and exact plug shapes are not published; they are in the packet as loose pieces and left off in the normal view.",
    "Encoders: clicks for each turn and push travel are not known; key and pad travel are estimates.",
    "Order of the first three lights at each pad: the guide lists one shot, toggle, hold and shows the lights, but does not print a name at each sign.",
    "The maker's Modular Stand is an accessory and not part of this packet.",
]
P.extra = dict(
    known_but_not_measured=[
        dict(piece="bottom screw, countersunk", count=6, src="BON", missing=["place", "size", "head"]),
        dict(piece="sticker on the underside", count=2, src="BON", missing=["place", "size", "text"]),
    ],
    lettering=dict(
        look="straight, slightly wide sans serif, in capitals; bold for the signs at the knobs and pads, medium for the big words, the grey boxes and the keys",
        font=None,
        note="the name of the typeface was not found; the word boxes give width and height of every word",
        white=WHITE,
        grey_boxes=GREY,
        grey_words=GREYW,
        dots=DOT,
        dark_words=DARK,
        turned_words="rect is the word box before turning, rot_deg turns it clockwise round its middle, covers is the place on the panel after turning",
    ),
    frame_of_the_printing=dict(
        how="read on flattened photos, then carried into the frame of the drawing by the places of 56 pads, keys and lights (x 0.99727, y 0.99878, shift 0.25 and -0.16 mm); already in every number",
        tol_mm=0.12,
    ),
)
P.brief = dict(
    summary="Flat black pad controller, about the size of a chocolate bar: eight large milky RGB pads, twelve milky keys with black windows, forty small lights, two fluted black encoders with an orange and a blue rim, dotted print fields, walls that lean in to a smaller base.",
    start_from="reloop-ready (same maker, milky RGB pads and small lights). The knob is not shared with the measured Reloop units: build it from this packet.",
    new_shapes=[
        "Encoder knob: straight cone with 12 round scoops that end in a small ledge, flat ring with a shallow dish on top.",
        "Two-step coloured rim below the knob, not lit.",
        "Case whose four walls lean in by 16 degrees, with an upright niche for the sockets in the left wall.",
        "Key with a milky frame that lights all round a flush black window.",
        "NEON word on the rear wall printed as outlines only.",
    ],
    watch=[
        "Switched off, pads are milky white, keys milky blue-grey, small lights dark grey.",
        "A lit pad is brightest in the middle and stays milky at its edge.",
        "The dots are print, not holes; the big words lie over the dots.",
    ],
)
P.play = [
    "SAMPLER, SLICER, HOT CUE, HOT LOOP: choose what the pads do; pressed again: PAD FX, LOOPED SLICER, FLIP, MANUAL LOOP (the key blinks).",
    "Keys 1 to 4: sample bank A to D or deck 1 to 4; with SHIFT: flip REC, ON, LOOP, START, or the output of the sampler.",
    "MODE / CENSOR, SLIP, SYNC: play mode, repeat and sync of a sample while a pad is held, or censor, slip and sync of the deck; with SHIFT: relative, internal, sync off.",
    "SHIFT: the second functions, printed in grey.",
    "Pads: sensitive to velocity and aftertouch, RGB light by mode.",
    "Five small lights at each pad: one shot, toggle, hold, repeat, sync of the sample in that pad.",
    "Left encoder: turn to browse, press to load; with SHIFT: sampler volume, back. Pad held and encoder turned: volume of that slot.",
    "Right encoder: turn for the loop size, press to set the loop; with SHIFT: loop shift, loop roll.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
